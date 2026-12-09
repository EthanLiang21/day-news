#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数字先知信号探针（digital-oracle skill 的可复用封装）。

用途：每期日报生成前运行，探测各 provider 在本机的连通性，采集可用交易数据信号，
输出结构化 JSON 供 data.json 的 oracle 字段引用。数据源不可用时如实记录，不编造。

用法：
    python scripts/oracle_probe.py                    # 全量探测，打印 JSON
    python scripts/oracle_probe.py --out signals.json # 写入文件
    python scripts/oracle_probe.py --quick            # 仅连通性探测，不取数

依赖：
    - skill 安装路径：~/.workbuddy/skills/digital-oracle（可用 --skill 指定）
    - uv + yfinance：YahooPriceProvider / YFinanceProvider / StooqProvider 需要
      安装：uv pip install --target <skill>/.deps yfinance
    - 其余 provider 纯标准库，零依赖、零 API Key。

注意：本机若 Yahoo 返回 429（IP 限流），价格趋势请用日报已核验的收盘序列替代。
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_SKILL = Path.home() / '.workbuddy' / 'skills' / 'digital-oracle'


def load_skill(path: Path):
    if not path.exists():
        raise SystemExit(f'[oracle_probe] skill 未安装：{path}\n请先 clone https://github.com/komako-workshop/digital-oracle 到该目录')
    sys.path.insert(0, str(path))
    deps = path / '.deps'
    if deps.exists():
        sys.path.insert(0, str(deps))


def probe(name, fn, out, detail=True):
    """单个 provider 探针：成功记录数据，失败如实记录原因。"""
    try:
        r = fn()
        out['available'].append(name)
        if detail:
            out['signals'][name] = json.loads(json.dumps(r, default=lambda o: getattr(o, '__dict__', str(o))))
        else:
            out['signals'][name] = 'OK'
        print(f'[{name}] OK', flush=True)
    except Exception as e:
        out['unavailable'].append({'provider': name, 'reason': repr(e)[:200]})
        print(f'[{name}] FAIL {repr(e)[:100]}', flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--skill', default=str(DEFAULT_SKILL))
    ap.add_argument('--out', default='')
    ap.add_argument('--quick', action='store_true', help='仅探测连通性')
    args = ap.parse_args()

    skill = Path(args.skill)
    load_skill(skill)

    from digital_oracle import (
        USTreasuryProvider, WorldBankProvider, WorldBankQuery,
        EastmoneyProvider, EastmoneyQuoteQuery, EastmoneyFundFlowQuery,
        EastmoneySectorFlowQuery, FearGreedProvider,
        CoinGeckoProvider, CoinGeckoPriceQuery,
        PolymarketProvider, PolymarketEventQuery,
        KalshiProvider, KalshiMarketQuery,
        CftcCotProvider, CftcCotQuery,
        DeribitProvider, DeribitFuturesCurveQuery,
        BisProvider, BisRateQuery,
        StooqProvider, PriceHistoryQuery,
    )

    out = {
        'fetched_at': datetime.now(timezone.utc).astimezone().isoformat(),
        'skill_version': '1.0.3',
        'available': [], 'unavailable': [], 'signals': {},
    }

    # 零依赖 + 本环境实测可用
    probe('treasury_yield_curve', lambda: USTreasuryProvider().latest_yield_curve(), out, not args.quick)
    probe('worldbank_gdp', lambda: WorldBankProvider().get_indicator(
        WorldBankQuery(indicator='NY.GDP.MKTP.CD', countries=('US', 'CN'))), out, not args.quick)
    probe('eastmoney_sector_flow', lambda: EastmoneyProvider().list_sector_fund_flow(
        EastmoneySectorFlowQuery(limit=10)), out, not args.quick)
    if not args.quick:
        probe('eastmoney_quote_600519', lambda: EastmoneyProvider().get_quote(
            EastmoneyQuoteQuery(symbol='600519')), out)
    # FearGreed：Skill 自带 CNN 端点在部分环境不可达，回退 alternative.me（同样零 Key）
    def _fear_greed():
        try:
            return FearGreedProvider().get_index()
        except Exception:
            import urllib.request
            with urllib.request.urlopen('https://api.alternative.me/fng/?limit=3', timeout=15) as resp:
                payload = json.load(resp)
            return {'source': 'alternative.me', 'latest': payload['data'][0]['value'],
                    'classification': payload['data'][0]['value_classification'],
                    'history': [x['value'] for x in payload['data']]}
    probe('fear_greed', _fear_greed, out, not args.quick)

    # 以下在本环境可能受限，探针如实记录（每期重跑即可知当期可用性）
    probe('coingecko', lambda: CoinGeckoProvider().get_prices(
        CoinGeckoPriceQuery(coin_ids=('bitcoin', 'ethereum'))), out, False)
    probe('polymarket', lambda: PolymarketProvider().list_events(
        PolymarketEventQuery(limit=3)), out, False)
    probe('kalshi', lambda: KalshiProvider().list_markets(
        KalshiMarketQuery(series_ticker='KXFED', limit=3)), out, False)
    probe('cftc_cot', lambda: CftcCotProvider().list_reports(
        CftcCotQuery(commodity_name='GOLD', limit=2)), out, False)
    probe('deribit', lambda: DeribitProvider().get_futures_term_structure(
        DeribitFuturesCurveQuery(currency='BTC')), out, False)
    probe('bis_rates', lambda: BisProvider().get_policy_rates(
        BisRateQuery(countries=('US', 'CN'), start_year=2023)), out, False)
    probe('stooq_gold', lambda: StooqProvider().get_history(
        PriceHistoryQuery(symbol='xauusd', limit=5)), out, False)

    text = json.dumps(out, ensure_ascii=False, indent=1)
    if args.out:
        Path(args.out).write_text(text, encoding='utf-8')
        print(f'\n[oracle_probe] 已写入 {args.out}')
    else:
        print('\n' + text)


if __name__ == '__main__':
    main()
