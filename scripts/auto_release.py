# -*- coding: utf-8 -*-
"""每期日报自动发布到 GitHub Releases（网页版优先，无需手动）。

设计（2026-12-08 定稿）：
  1. Release 只放「网页版」：tag 指向当期 main commit，说明含 Pages 在线链接与本期要点，不上传离线包附件。
  2. 发布前删除所有旧 Release，永远只保留最新一期（符合用户"不留老版本"要求）。
  3. 本地离线包只保留当期一份（覆盖式），旧日期的离线 zip 自动清理。
  4. 凭据只从 git credential 读取，不落盘、不打印、不写入任何文件。
  5. github.com 不可达时 api.github.com 仍可用，全部走 REST API。

用法：
  python3 scripts/auto_release.py --date 2026-12-08
  python3 scripts/auto_release.py --date 2026-12-08 --workspace <工作区绝对路径>
"""
import argparse, json, re, subprocess, sys, urllib.error, urllib.request
from pathlib import Path

OWNER, REPO = 'EthanLiang21', 'day-news'
API = 'https://api.github.com'
UA = 'day-news-auto-release'


def token_from_git() -> str:
    cred = subprocess.run(
        ['git', 'credential', 'fill'],
        input='protocol=https\nhost=github.com\n\n',
        capture_output=True, text=True, check=True,
    ).stdout
    for line in cred.splitlines():
        if line.startswith('password='):
            return line.split('=', 1)[1]
    raise RuntimeError('git credential 未返回 password')


def api(method: str, path: str, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        API + path, data=data, method=method,
        headers={
            'Authorization': f'Bearer {TOKEN}',
            'Accept': 'application/vnd.github+json',
            'Content-Type': 'application/json',
            'User-Agent': UA,
            'X-GitHub-Api-Version': '2022-11-28',
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        detail = e.read().decode('utf-8', 'ignore')[:300]
        raise RuntimeError(f'{method} {path} HTTP {e.code}: {detail}') from e


def build_body(date: str) -> str:
    return f"""## 每日重点资讯与行情日报 · {date}

**在线版（网页版）**：https://ethanliang21.github.io/day-news/

本期行情面板、热点特辑（4 大焦点 × 4 条）、AI / 科技 / 金融 / 地缘各 15 条、美股七姐妹、美国经济数据日历均已上线。所有数据口径与来源见网页内标注。

> 本 Release 只发布网页版；离线包按"仅保留最新一份"策略在本地维护，不随 Release 分发。历史版本可通过仓库 git 记录回溯。
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', required=True, help='发布日期 YYYY-MM-DD')
    ap.add_argument('--workspace', default=None, help='工作区绝对路径（用于清理旧离线包）')
    args = ap.parse_args()
    date = args.date
    assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', date), f'日期格式错误: {date}'
    ymd = date.replace('-', '.')
    tag = f'v{ymd}'

    global TOKEN
    TOKEN = token_from_git()

    # 1) 找到 main  HEAD（Release 必须指向已推送的当期 commit）
    ref = api('GET', f'/repos/{OWNER}/{REPO}/git/ref/heads/main')
    head = ref['object']['sha']
    print(f'main HEAD = {head[:7]}')

    # 2) 删除所有旧 Release（只留最新一期）
    releases = api('GET', f'/repos/{OWNER}/{REPO}/releases?per_page=100')
    for r in releases:
        if r['tag_name'] == tag:
            # 同名 Release：先删，保证幂等重建、且不携带旧附件
            api('DELETE', f'/repos/{OWNER}/{REPO}/releases/{r["id"]}')
            print(f'deleted same-tag release {r["tag_name"]}')
        else:
            api('DELETE', f'/repos/{OWNER}/{REPO}/releases/{r["id"]}')
            print(f'deleted old release {r["tag_name"]}')

    # 3) 创建新 Release（网页版：target_commitish 用 main，短 SHA 会 422）
    rel = api('POST', f'/repos/{OWNER}/{REPO}/releases', {
        'tag_name': tag,
        'target_commitish': 'main',
        'name': f'每日重点资讯与行情日报 {date}',
        'body': build_body(date),
        'draft': False,
        'prerelease': False,
        'generate_release_notes': False,
    })
    print(f'RELEASE {tag}: {rel["html_url"]}')

    # 4) 清理本地旧离线包：只保留当期一份
    if args.workspace:
        ws = Path(args.workspace)
        for p in list(ws.glob('DayNews_*Offline*.zip')) + list(ws.glob('DayNews_*离线版*.zip')):
            if date in p.name:
                continue
            p.unlink()
            print(f'deleted old offline zip: {p.name}')

    print('AUTO_RELEASE DONE')
    return 0


if __name__ == '__main__':
    sys.exit(main())
