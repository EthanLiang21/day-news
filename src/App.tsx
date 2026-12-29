import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import {
  GlassBadge, GlassButton, GlassButtonGroup,
  GlassButtonGroupItem, GlassCard, GlassTabs,
} from './components/liquid-glass'
import { GlassSearch, type GlassSearchLayer } from './components/liquid-glass/glass-search'
import { GlassSelect } from './components/liquid-glass/glass-select'
import { GlassDialog, GlassDialogContent, GlassDialogDescription, GlassDialogFooter, GlassDialogTitle, GlassDialogClose } from './components/liquid-glass/glass-dialog'
import { GlassToaster } from './components/liquid-glass/glass-toast'
import type { GlassOptics } from './components/liquid-glass/glass-layer'
import { decideTier, hardwareHint, hasWebGL2, sampleFps, TIER_CONFIG, type Tier } from './lib/perf'
import DATA_JSON from './data.json'
import { BRAND_SVG } from './brandAssets'

const D = DATA_JSON as any

/* 【全局玻璃光学】苹果原生玻璃：白色细描边 + 冷灰外轮廓 + 轻饱和，让光斑透进来又保证文字可读。此处可按喜好改描边强度与饱和。 */
const OPT: GlassOptics = {
  borderColor: '#ffffff', borderAlpha: 0.72, borderWidth: 1,
  outlineColor: '#64748b', outlineAlpha: 0.16, outlineWidth: 0.6,
  saturation: 1.35, frostMix: 0.92,
}
const OPT_STRONG: GlassOptics = { ...OPT, borderAlpha: 0.9, outlineAlpha: 0.22, saturation: 1.5 }

/* 富文本：数据提取保留原文 HTML（含来源链接与粗体），原样渲染，零文字改动。
   【安全加固】只对 <a> 标签补 rel="noopener noreferrer"、阻断 javascript: 协议，
   不改写任何可见文字、不调整链接结构、不做 HTML 序列化（保证原文逐字一致）。 */
const A_TAG_RE = /<a\b([^>]*)>/gi
function safeRichHtml(html: string): string {
  if (!html || html.indexOf('<a') < 0) return html
  return html.replace(A_TAG_RE, (match: string, attrs: string) => {
    if (/javascript\s*:/i.test(attrs)) {
      return match.replace(/href\s*=\s*(['"]?)\s*javascript:[^'">]*\1/i, 'href="#"')
    }
    const rel = /\brel\s*=\s*(['"])([^'"]*)\1/i.exec(attrs)
    if (rel) {
      const v = rel[2]
      const need = ['noopener', 'noreferrer'].filter(t => !new RegExp('\\b' + t + '\\b', 'i').test(v))
      return need.length ? match.replace(/\brel\s*=\s*(['"])[^'"]*\1/i, `rel="${[v.trim(), ...need].join(' ')}"`) : match
    }
    return `<a${attrs} rel="noopener noreferrer">`
  })
}
function Rich({ html, className }: { html: string; className?: string }) {
  return <span className={className} dangerouslySetInnerHTML={{ __html: safeRichHtml(html || '') }} />
}

/* 【品牌 Logo·官方矢量】已从 Wikimedia Commons / simple-icons / thesvg / Material Icons 联网核实，
   统一存放在 brandAssets.ts，全部离线内联，不使用外部图片或 CDN。指数字标为宽版，公司 logo 为方形。
   可改内容：换新版 logo 只需替换 brandAssets.ts 对应 vb / body；新增标的只需在 QUOTE_LOGO / M7_LOGO 加映射。 */
function BrandLogo({ kind, size = 40 }: { kind: string; size?: number }) {
  const asset = BRAND_SVG[kind]
  const wide = kind === 'ixic' || kind === 'spx'
  const box = {
    width: wide ? Math.round(size * 1.75) : size,
    height: size,
    viewBox: asset ? asset.vb : '0 0 24 24',
    role: 'img' as const,
    'aria-hidden': true as const,
  }
  return <svg {...box} dangerouslySetInnerHTML={{ __html: asset ? asset.body : '' }} />
}

/* 七姐妹 idx → logo kind：01~07 依次对应七家公司；未知 idx 回退为序号文本 */
const M7_LOGO: Record<string, string> = {
  '01': 'aapl', '02': 'msft', '03': 'googl', '04': 'amzn', '05': 'nvda', '06': 'meta', '07': 'tsla',
}
/* 报价卡顺序 → logo kind：黄金 / 纳指 / 标普 */
const QUOTE_LOGO = ['gold', 'ixic', 'spx']

/* ---------- SVG 折线图（涨绿跌红，按区间首末自动定色；走势/数据表用 GlassTabs 切换） ---------- */
function Sparkline({ code, title, desc }: { code: 'sp' | 'ix' | 'au'; title: string; desc: string }) {
  const [mode, setMode] = useState('chart')
  const s = D.chartData[code]
  const vals: number[] = s.values
  const min = Math.min(...vals), max = Math.max(...vals), span = max - min || 1
  const W = 320, H = 130, pad = 10
  const pts = vals.map((v: number, i: number) => {
    const x = pad + (i * (W - 2 * pad)) / (vals.length - 1)
    const y = pad + (1 - (v - min) / span) * (H - 2 * pad)
    return [x, y] as const
  })
  const path = pts.map((p: readonly [number, number], i: number) => `${i ? 'L' : 'M'}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' ')
  const first = parseFloat(String(s.changes[s.changes.length - 1]).replace('%', ''))
  const color = first >= 0 ? 'var(--up)' : 'var(--down)'
  const area = `${path} L${pts[pts.length - 1][0].toFixed(1)},${H - pad} L${pts[0][0].toFixed(1)},${H - pad} Z`

  return (
    <div className="glass-card css-panel chart-card hoverable">
      <div className="chart-head">
        <h4>{title}</h4>
        <GlassTabs aria-label={`${title}视图切换`} size="sm" value={mode} onValueChange={setMode}
          options={[{ value: 'chart', label: '走势图' }, { value: 'table', label: '数据表' }]} />
      </div>
      <div className="chart-desc">{desc}</div>
      {mode === 'chart' ? (
        <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={`${title}逐日收盘走势`}>
          <defs>
            <linearGradient id={`grad-${code}`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor={color} stopOpacity=".28" />
              <stop offset="100%" stopColor={color} stopOpacity="0" />
            </linearGradient>
          </defs>
          <line x1={pad} y1={H - pad} x2={W - pad} y2={H - pad} stroke="#cbd5e1" strokeWidth="1" />
          <path d={area} fill={`url(#grad-${code})`} />
          <path d={path} fill="none" stroke={color} strokeWidth="2.6" strokeLinejoin="round" strokeLinecap="round" />
          {pts.map((p: readonly [number, number], i: number) => (
            <circle key={i} cx={p[0]} cy={p[1]} r="2.8" fill="#fff" stroke={color} strokeWidth="1.7" />
          ))}
        </svg>
      ) : (
        <div className="table-scroll ct-scroll">
          <table className="ct-table">
            <thead><tr><th>日期</th><th>收盘</th><th>涨跌</th></tr></thead>
            <tbody>
              {s.dates.map((d: string, i: number) => {
                const c = String(s.changes[i]); const up = c.startsWith('+')
                return <tr key={d}><td>{d}</td><td>{s.values[i].toLocaleString()}</td>
                  <td className={up ? 'up' : c.startsWith('-') ? 'down' : ''}>{c}</td></tr>
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

/* ---------- 资讯条目卡：高档真实 WebGL 玻璃，中/低档 CSS 毛玻璃（视觉近似，成本大降） ---------- */
function ItemCard({ id, children, brand }: { id?: string; children: ReactNode; brand?: string }) {
  /* 条目卡统一用 CSS 玻璃：67 张卡若用真实 WebGL，滚动时 67 个画布反复采样背景，是卡顿主因。
     七姐妹卡额外传 brand：在卡内铺一层虚化大 logo（液态玻璃质感由 CSS 高光描边实现，不新增 WebGL 画布）。 */
  return <div id={id} className={`glass-card css-panel item hoverable${brand ? ' m7-branded' : ''}`}>
    {brand ? <span className="m7-watermark" aria-hidden><BrandLogo kind={brand} size={132} /></span> : null}
    {children}
  </div>
}

/* 【数字先知板块】基于 digital-oracle skill 方法论：用真实交易数据给概率估计。
   结构：分层信号表 → 共鸣/背离 → 时间分层 → 概率表 → 结论 → 子结论/风险/监测信号。
   全部 CSS 玻璃，零 WebGL 画布，滚动不重采样；文案可在 data.json 的 oracle 字段改。 */
function OracleSection() {
  const O = D.oracle
  if (!O || !O.reports) return null
  const [open, setOpen] = useState<Record<string, boolean>>({ [O.reports[0].id]: true })
  return (
    <>
      <div className="oracle-intro css-panel">
        <Rich html={O.intro} />
        <div className="oracle-limited"><strong>数据源受限如实声明：</strong><Rich html={O.limited} /></div>
      </div>
      {O.reports.map((r: any) => (
        <div key={r.id} className="oracle-report">
          <button className="oracle-toggle css-panel" onClick={() => setOpen(p => ({ ...p, [r.id]: !p[r.id] }))}
            aria-expanded={!!open[r.id]}>
            <span className="oracle-toggle-txt">
              <strong><Rich html={r.title} /></strong>
              <small><Rich html={r.subtitle} /></small>
            </span>
            <span className={'oracle-chev' + (open[r.id] ? ' open' : '')} aria-hidden>▾</span>
          </button>
          {open[r.id] ? <div className="oracle-body css-panel">
            {/* 分层信号表：每层一个子标题 + 表格，第三列是「从价格到含义」的推理 */}
            {r.layers.map((ly: any, li: number) => (
              <div className="oracle-layer" key={li}>
                <h4 className="oracle-layer-h">第 {li + 1} 层 · <Rich html={ly.name.split('· ')[1] || ly.name} /></h4>
                <p className="oracle-layer-d"><Rich html={ly.desc} /></p>
                <div className="table-scroll oracle-tscroll"><table className="oracle-tbl">
                  <thead><tr><th>信号</th><th>数据</th><th>价格在说什么</th></tr></thead>
                  <tbody>{ly.rows.map((rw: any, ri: number) => (
                    <tr key={ri}><td><Rich html={rw.sig} /></td><td className="odata"><Rich html={rw.data} /></td><td><Rich html={rw.meaning} /></td></tr>
                  ))}</tbody>
                </table></div>
              </div>
            ))}
            <div className="oracle-analysis">
              <div className="oracle-an"><h5>共鸣信号</h5><Rich html={r.resonance} /></div>
              <div className="oracle-an"><h5>关键背离</h5><Rich html={r.divergence} /></div>
              <div className="oracle-an"><h5>时间分层</h5><Rich html={r.time} /></div>
            </div>
            <h4 className="oracle-h4">概率估计</h4>
            <div className="table-scroll oracle-tscroll"><table className="oracle-tbl oracle-prob">
              <thead><tr><th>情景</th><th>概率</th><th>依据</th></tr></thead>
              <tbody>{r.probRows.map((pr: any, pi: number) => (
                <tr key={pi}><td><Rich html={pr[0]} /></td><td className="oprob"><Rich html={pr[1]} /></td><td><Rich html={pr[2]} /></td></tr>
              ))}</tbody>
            </table></div>
            <p className="oracle-path"><strong>{r.path}</strong></p>
            <p className="oracle-logic"><Rich html={r.logic} /></p>
            <div className="oracle-concl"><span className="oracle-concl-tag">结论</span><Rich html={r.conclusion} /></div>
            <div className="oracle-grid2">
              <div className="oracle-box"><h5>子结论</h5><table className="oracle-mini"><tbody>
                {r.subs.map((sb: any, si: number) => <tr key={si}><td><Rich html={sb[0]} /></td><td><Rich html={sb[1]} /></td><td className="oconf"><Rich html={sb[2]} /></td></tr>)}
              </tbody></table></div>
              <div className="oracle-box"><h5>风险情景</h5>
                <p className="oracle-risk up"><strong>上行风险：</strong><Rich html={r.upside} /></p>
                <p className="oracle-risk down"><strong>下行风险：</strong><Rich html={r.downside} /></p>
              </div>
            </div>
            <h5 className="oracle-h5">需要监测的信号</h5>
            <div className="table-scroll oracle-tscroll"><table className="oracle-tbl">
              <thead><tr><th>信号</th><th>当前值</th><th>触发阈值</th><th>含义</th></tr></thead>
              <tbody>{r.watch.map((wt: any, wi: number) => (
                <tr key={wi}><td><Rich html={wt[0]} /></td><td className="odata"><Rich html={wt[1]} /></td><td className="othr"><Rich html={wt[2]} /></td><td><Rich html={wt[3]} /></td></tr>
              ))}</tbody>
            </table></div>
            <p className="oracle-source"><Rich html={r.source} /></p>
          </div> : null}
        </div>
      ))}
    </>
  )
}

function NewsItem({ it, m7 = false, id }: { it: any; m7?: boolean; id?: string }) {
  const fields: [string, string, string?][] = m7
    ? [['最新行情', it.quote], ['重要动态', it.news], ['解读', it.read]]
    : [['事件摘要', it.summary, 'hd-keep'], ['关注原因', it.why], ['潜在影响', it.impact]]
  /* 【七姐妹·logo 化】去掉 01~07 序号，换成公司 logo 徽章并放大突出；背景另有虚化同款 logo */
  const brand = m7 ? (M7_LOGO[String(it.idx).padStart(2, '0')] || '') : ''
  return (
    <ItemCard id={id} brand={brand}>
      <div className="ih">
        {brand
          /* 【品牌徽章·12-09 B机】给徽章挂 data-brand，CSS 按品牌上玻璃光环色；可改映射色，勿删属性 */
          ? <span className="m7-logo" data-brand={brand}><BrandLogo kind={brand} size={40} /></span>
          : <span className="idx">{it.idx}</span>}
        <h4><Rich html={it.title} />{it.tag ? <span className="tag">{it.tag}</span> : null}</h4>
      </div>
      <table><tbody>
        {fields.map(([label, val, cls]) => val ? (
          <tr key={label}><th className={cls}>{label}</th><td><Rich html={val} /></td></tr>
        ) : null)}
        <tr><th>{m7 ? '来源与时间' : '来源与发布时间'}</th><td><Rich html={it.source || ''} /></td></tr>
      </tbody></table>
    </ItemCard>
  )
}

/* ---------- 热点特辑（本期新增）---------- */
/* 【特辑组件】用于四大焦点（国内/美国/亚太/世界）纵深追踪。
   性能取舍：分类切换用官方 GlassTabs 的液态玻璃滑片（仅 1 个 WebGL 画布，切换时有折射形变），
   16 条报道卡全部用 CSS 玻璃（零 WebGL、滚动不重采样），平衡画面质感与性能。
   可改内容：全部文案在 data.json 的 special 字段；配色在 report.css 的 .special-* 类。 */
function SpecialSection() {
  const s = D.special
  const [active, setActive] = useState<string>(s.cats[0].key)
  const cat = s.cats.find((c: any) => c.key === active) ?? s.cats[0]
  return (
    <section className="block special-block" id="special">
      <div className="glass-card css-panel block-card special-card">
        {/* 【特辑·深色窄标带】质感锚点，沿用交易所数据带的深色语汇，可改标签与计数文案 */}
        <div className="special-band">
          <span className="special-band-dot" aria-hidden />
          <span className="special-band-label">{s.tag}</span>
          <span className="special-band-count">4 个焦点 · {s.cats.reduce((n: number, c: any) => n + c.items.length, 0)} 条纵深</span>
        </div>
        <div className="block-hd special-hd">
          <span className="block-num special-star" aria-hidden>◆</span>
          <h2>{s.title}</h2>
          <span className="badge-cn">专题纵深</span>
        </div>
        {/* 【特辑·导语】一句话说明四个焦点如何选取，可改 */}
        <p className="special-intro">{s.intro}</p>
        {/* 【12-29 早间主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把早间锚点之后新增的四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">今日主线</span>
          <span className="css-pill done"><i className="css-dot" />隔夜收盘 <b>纳指 25,090.63 −0.38% · 标普 7,418.97 −0.16% · 费半 +0.84%</b></span>
          <span className="css-pill done"><i className="css-dot" />黄金与汇率 <b>10:54:00 快照 3,609.06（+0.41%）· 中间价 6.7002 升 15bp</b></span>
          <span className="css-pill done"><i className="css-dot" />AI 与算力 <b>Codex Cloud 手机预览 · 混元 Hypa · OpenAI Agents SDK</b></span>
          <span className="css-pill wait"><i className="css-dot" />跨年变量 <b>古巴断交与安理会紧急会议 · 5Y 拍卖 4.888% · 1 月加息 82.7%</b></span>
          <span className="css-note">以 B 机 12-28 晚间版（20:35）为去重锚点 · 四条主线同源归并，详见下方 16 条纵深</span>
        </div>
        {/* 【特辑·分类切换】官方液态玻璃滑片；只渲染一个 GlassTabs，不随条目增长 */}
        <div className="special-tabs">
          <GlassTabs aria-label="特辑焦点分类" size="sm" value={active} onValueChange={setActive}
            options={s.cats.map((c: any) => ({ value: c.key, label: c.label }))} />
        </div>
        {/* 【特辑·当前焦点标题区】headline + lead 两级层级，切换时 key 变化触发淡入，可改标题层级 */}
        <div className="special-focus" key={cat.key}>
          <div className="special-focus-region" style={{ ['--focus-hue' as any]: cat.hue }}>
            <span className="special-region-dot" aria-hidden />{cat.region}
          </div>
          <h3 className="special-headline">{cat.headline}</h3>
          <p className="special-lead">{cat.lead}</p>
        </div>
        {/* 【特辑·报道卡网格】纯 CSS 玻璃；桌面 2 列、窄屏单列。字段标签可改 */}
        <div className="special-grid">
          {cat.items.map((it: any, i: number) => (
            <div className="glass-card css-panel item hoverable special-item" key={`${cat.key}-${i}`}>
              <div className="ih">
                <span className="idx">{String(i + 1).padStart(2, '0')}</span>
                <h4>{it.title}{it.tag ? <span className="tag">{it.tag}</span> : null}</h4>
              </div>
              <table><tbody>
                <tr><th className="hd-keep">事件摘要</th><td><Rich html={it.summary} /></td></tr>
                <tr><th>关注与影响</th><td><Rich html={it.impact} /></td></tr>
                {/* 【12-11 A机修复】特辑来源此前以纯文本渲染，HTML 链接会显示成尖括号源码；改用 Rich 渲染为可点击链接，时间仍为纯文本。 */}
                <tr><th>来源与时间</th><td><Rich html={it.source} /> · {it.time}</td></tr>
              </tbody></table>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}

/* ---------- 行情面板 ---------- */
function MarketPanel({ tier }: { tier: Tier }) {
  const [paused, setPaused] = useState(false)
  const fx = D.fx
  return (
    <>
      <div className={`tape${paused ? ' paused' : ''}`} id="tape">
        <div className="tape-label"><span className="tape-dot" />MARKET SNAPSHOT
          {/* 【暂停按钮】普通 button + 高对比样式：深色数据带上官方玻璃的半透明白看不清，改用实心描边按钮 */}
          <button type="button" className="tape-toggle"
            aria-label="暂停或继续滚动" onClick={() => setPaused(!paused)}>{paused ? '▶ 继续' : '❚❚ 暂停'}</button>
        </div>
        <div className="tape-viewport"><div className="tape-track">
          {/* 【行情带·8 项】按双机契约保留 8 项布局与无缝循环，只替换数值与时点；涨绿跌红按方向标注。
              两组等宽且各带末尾补白，配合 CSS -50% 位移实现无缝循环，消除接缝跳动。
              【12-29 早间可改区】中间价为 12-29 09:15 官方值 6.7002（调升 15bp）；
              A 股与港股为 12-29 10:45 盘中快照（上证 +0.01%、恒指 +1.07%，非收盘）；
              美股为 12-28 真实收盘定稿（em.closed，纳指 −0.38%/标普 −0.16%，新华社 05:43:09 确认）；
              黄金为 10:54:00 秒级快照 3,609.06（+0.41%）、美元 10:45 盘中 106.40（−0.04%）；
              第 7 项为 BTC 10:40 场外连续交易快照 49,064（+0.83%，涨绿，不标收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7002</b><em>12-29 09:15 · 调升 15bp</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,554.20</b><em className="up">10:45 盘中 · +0.01%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,624.08</b><em className="up">10:45 盘中 · +1.07%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,609.06</b><em className="up">10:54:00 · +0.41%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,090.63</b><em className="down closed">12-28 收 · −0.38%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.40</b><em className="down">10:45 盘中 · −0.04%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>49,064</b><em className="up">10:40 · +0.83%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,418.97</b><em className="down closed">12-28 收 · −0.16%</em></span>
            </span>
          ))}
        </div></div>
      </div>

      {/* 【周末休市提示条·12-27 周日版】明示周末休市口径，数据为最近交易日收盘或周末快照。
          wn-day chip 改回「周日续更 · DAY 2」淡琥珀磨砂胶囊，与周六版一眼区分；纯 CSS、无竖条/无 WebGL。
          可写/可改：wn-txt 文案按当期时段改，wn-chip 为关键时点胶囊；三卡强调色由 CSS 自动处理勿手改。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="weekend-notice" role="note">
        <span className="wn-label">周末休市 · WEEKEND</span>
        <span className="wn-day">周日续更 · DAY 2</span>
        <span className="wn-txt">周日全球主要市场休市，无新中间价与美股收盘：人民币沿用 12-25 官方中间价 <span className="wn-chip">6.7004</span>，A 股 12-25 收盘、港股与美股为 12-24 最近真实收盘（12-25 圣诞节与 12-26/27 周末休市，不虚构新收盘），黄金为现货金带秒停盘快照，BTC 为场外连续交易品种。周日续更消息面与下周展望见下方四板块。</span>
        {/* 【12-20 B机可见排版优化｜wn-next】「下周一恢复交易」导航胶囊：淡青绿磨砂与琥珀周末标识形成语义对比，
            纯 CSS、999px、四周细描边、无竖条/WebGL、窄屏换行；文案可改、类名与结构勿删。 */}
        <span className="wn-next">下周一 12-28 恢复交易 →</span>
      </div>}
      {/* 【12-26 B机可见排版优化｜周末双口径对照条】紧邻周末提示条下方新增一行「双口径·不混用」胶囊对照，
          把最容易混淆的「现货金带秒快照 vs RSI 日收盘序列」「CFETS 官方中间价 vs 场外连续品种」前置并列；
          复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          tabular-nums 等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
          可写/可改：四枚胶囊的时点与数值，以及末尾口径提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">双口径对照</span>
        <span className="css-pill done"><i className="css-dot" />现货金快照 <b>00:44:39 UTC · 3,636.99</b></span>
        <span className="css-pill wait"><i className="css-dot" />日收盘序列 <b>RSI 12-24 · 3,642.24</b></span>
        <span className="css-pill done"><i className="css-dot" />官方中间价 <b>12-25 09:15 · 6.7004</b></span>
        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 11:44:05 · 49,280</b></span>
        <span className="css-note">带秒时间戳仅指源端停盘快照而非实时撮合 · 快照与日收盘序列、中间价与即期均严格分列不混用</span>
      </div>}
      {/* 【12-27 B机本期可见排版优化｜周日增量三组进展】在双口径对照条下方再前置一行「窗口增量」纯 CSS 胶囊条，
          把 12-26 12:00 之后新增的 AI 编码/具身、终端/鸿蒙、宏观政策与地缘四条增量一眼可见地分组呈现，
          避免读者在 67 条正文里逐条比对去重锚点；复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：
          999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；
          edition 门控仅周末显示，下期保留结构只换文案。
          可写/可改：四枚胶囊的分组标签与增量摘要，以及末尾去重锚点提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">周日增量</span>
        <span className="css-pill done"><i className="css-dot" />AI 编码与具身 <b>Qwen Code 0.32.0 · 优必选第 5000 台下线</b></span>
        <span className="css-pill done"><i className="css-dot" />终端与鸿蒙 <b>荣耀 WIN 10000mAh · 开源鸿蒙 13.5 亿台</b></span>
        <span className="css-pill wait"><i className="css-dot" />宏观与政策 <b>1 月加息 85% · 1-2 芯片法案期限</b></span>
        <span className="css-pill wait"><i className="css-dot" />地缘两面 <b>基辅大规模空袭 · 泰柬立即停火</b></span>
        <span className="css-note">以 B 机 12-26 周末版（12:00）为去重锚点 · 只写其后新增或下周展望，同源事件不在四板块重复计入</span>
      </div>}

      {/* 【晚间行情时点条·12-28】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-24 收盘（settled）/ A/H 12-28 收盘（closed）/ 本周焦点。
          【12-29 早间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">早间 · 定稿</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>12-29 09:15</b><em>6.7002（调升 15bp）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>10:54:00 快照</b><em>3,609.06 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-28 收盘</b><em>25,090.63 / 7,418.97</em></span>
          <span className="ss-pill"><i className="ss-dot live" />A/H<b>12-29 10:45 盘中</b><em>沪指 3,554.20 · 恒指 22,624.08</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>跨年数据与法案生效</b><em>12-31 03:00 FOMC 纪要 · 21:30 初请 · 1-1 芯片法案</em></span>
        </span>
      </div>
      {/* 【12-28 B机本期可见排版优化｜定稿与盘前风险对照条】在时点条下方新增一行「收盘定稿 / 盘前风险」并列胶囊，
          把早间锚点之后最容易混淆的四类状态（A/H 已收盘、黄金带秒快照、美股沿用 12-24 收盘＋盘前期指、跨年拍卖与法案）
          一次前置对照，读者无需逐块翻看即可判断哪些是定稿、哪些仍是快照与未开盘预期。
          复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          tabular-nums 等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；
          edition 门控仅晚间显示，A 机早间版自动隐藏，下期保留结构只换文案。
          可写/可改：四枚胶囊的状态标签与当期数值、末尾口径提示。 */}
      {String(D.edition?.label || "").includes("晚间") && <div className="cal-status-strip" role="note">
        <span className="css-label">定稿与盘前</span>
        <span className="css-pill done"><i className="css-dot" />A/H 收盘定稿 <b>沪指 3,553.67 −0.11% · 恒指 22,383.55 −1.38%</b></span>
        <span className="css-pill done"><i className="css-dot" />黄金带秒快照 <b>10:54:00 · 3,609.06（+0.41%）</b></span>
        <span className="css-pill wait"><i className="css-dot" />美股盘前风险 <b>沿用 12-24 收 · 期指 −0.9%~−1.1% · VIX +15%</b></span>
        <span className="css-pill wait"><i className="css-dot" />跨年变量 <b>1,830 亿拍卖 · 芯片法案 1-2 · 1 月加息 85%</b></span>
        <span className="css-note">收盘定稿与带秒快照、盘前指标严格分列 · 12-28 22:30 美股开盘前不虚构新收盘</span>
      </div>}
      {/* 【12-23 A机本期可见排版优化｜今日关键时点胶囊条】在时点条与焦点三卡之间前置一行当日节奏胶囊，
          读者不逐块翻看即可先看到中间价、黄金快照、PCE 与假期提前收盘四个关键时点。
          复用既有 .cal-status-strip/.css-pill 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；B 机保留结构只换文案。 */}
      {/* 【12-29 A机早间可改区】保留「今日时点」胶囊条结构与类名，只换晚间收盘定稿与盘前时点文案；
          可写/可改：胶囊中的时点与数值，快照值均显式标注时点。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">早间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>官方中间价 6.7002（调升 15bp，2022-07-11 以来最高）</b></span>
        <span className="css-pill done"><i className="css-dot" />00:30 / 02:02 <b>2Y/5Y 国债拍卖得标 4.864% / 4.888%</b></span>
        <span className="css-pill done"><i className="css-dot" />05:43 <b>美股 12-28 收盘 · 纳指 −0.38% · 标普 −0.16% · 费半 +0.84%</b></span>
        <span className="css-pill done"><i className="css-dot" />10:45 <b>A/H 盘中 · 沪指 3,554.20 +0.01% · 恒指 22,624.08 +1.07%</b></span>
        <span className="css-pill done"><i className="css-dot" />10:54:00 <b>现货金 3,609.06（+0.41% 快照）· 10:45 DXY 106.40</b></span>
        <span className="css-note">12-29 22:00 Case-Shiller/FHFA 房价 · 12-30 22:45 芝加哥 PMI 与 23:30 EIA · 12-31 03:00 FOMC 纪要与 21:30 初请</span>
      </div>
      {/* 【12-24 A机本期可见排版优化｜假期时段胶囊条】圣诞节跨市场休市错位，
          在今日时点条与焦点三卡之间前置一行「复市时段」胶囊，把 A 股/港股已开盘、美股待开盘、
          节后复市时点一次说清。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
          999px 圆角、四周细描边（非左侧竖条）、语义色圆点只区分信息类型不表示涨跌、无动画、
          无 WebGL、窄屏自动换行；B 机保留结构只换文案。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">跨年时段</span>
        <span className="css-pill done"><i className="css-dot" />12-28 22:30—05:00 <b>美股复市收盘 · 三指数小幅收跌、费半 V 型 +0.84%</b></span>
        <span className="css-pill done"><i className="css-dot" />12-29 09:15 / 10:54 <b>中间价 6.7002 升 15bp · 现货金快照 3,609.06</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-29 22:00 / 12-31 03:00 <b>10 月房价 · FOMC 12 月纪要</b></span>
        <span className="css-note">A/H 为 12-29 10:45 盘中快照非收盘，美股为 12-28 真实收盘定稿 · 12-31 美债提前收市、2027-01-01 元旦休市</span>
      </div>
      {/* 【12-28 A机本期可见排版优化｜节后复市四节点等分横排】在原三等分横排基础上扩展为四列等分，
          把「12-28 复市盘中 / 12-28 21:30 首批硬数据 / 12-31 03:00 FOMC 纪要 / 12-31 21:30 初请与 1-2 法案」四节点并列前置；
          读者不必在日历 table 与时段说明之间来回比对即可确认跨年周全部方向性时点。
          复用纯 CSS 网格 .reopen-grid/.reopen-cell：桌面四列、820px 以下单列，顶部 2px 横向渐隐高光线、
          四周 1px 细描边（非左侧纯色竖条）、tabular-nums 等宽数字、无动画、无 WebGL；B 机保留四节点结构只换文案。
          可写/可改：四张卡的时间与事件文案，以及卡片配色（在 src/report.css 的 .reopen-* 规则）。 */}
      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">跨年时钟 · 01</span><b>12-28 美股收盘</b><em>纳指 25,090.63（−0.38%）、标普 7,418.97（−0.16%）、道指 −0.11%，费半 +0.84% 尾盘 V 型翻红</em></div>
        <div className="reopen-cell"><span className="reopen-k">跨年时钟 · 02</span><b>12-29 09:15 / 10:54</b><em>人民币中间价 6.7002 调升 15bp 创 2022-07-11 以来最高（MOP 官方 1.2057）；现货金 3,609.06（+0.41%）</em></div>
        <div className="reopen-cell"><span className="reopen-k">跨年时钟 · 03</span><b>12-31 03:00</b><em>FOMC 12 月会议纪要（12:0 加息 25bp 至 4.00%–4.25%），关注 2027 加息节奏分歧与 CME 1 月 82.7% 定价</em></div>
        <div className="reopen-cell"><span className="reopen-k">跨年时钟 · 04</span><b>12-31 21:30 / 1-1</b><em>当周初请失业金（前值 18.1 万 / 预期 18.5 万）；芯片法案 1 月 1 日自动成法窗口与中方反制预案</em></div>
      </div>
      {/* 【今日焦点·12-28 B机晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦 A/H 收盘分化、现货金带秒快照与美元走强、AI 编码与具身开源及美军对古巴「有限打击」。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">隔夜美股</span><span className="focus-txt">12-28 真实收盘纳指 <b className="down">25,090.63（−96.52/−0.38%）</b>、标普 <b className="down">7,418.97（−11.96/−0.16%）</b>、道指 <b className="down">−0.11%</b>，费半 <b className="up">9,825.07（+0.84%）</b>尾盘 V 型；12-29 10:45 盘中沪指 <b className="up">3,554.20（+0.01%）</b>、恒指 <b className="up">22,624.08（+1.07%）</b></span></div>
<div className="focus-chip"><span className="focus-tag">议息倒计时</span><span className="focus-txt">09:15 官方中间价 <b>6.7002（调升 15bp，2022-07-11 以来最高；MOP 官方 1.2057）</b>；现货金 <b className="up">3,609.06（10:54:00 快照，+14.61/+0.41%）</b>；10Y <b>5.04%</b>、DXY <b>106.417</b>、CME 1 月加息 <b>82.7%</b>；<b>12-31 03:00 FOMC 纪要</b></span></div>
<div className="focus-chip"><span className="focus-tag">资金切换</span><span className="focus-txt">2Y/5Y 拍卖得标 <b>4.864%/4.888%</b>、SOFR <b>4.22%</b>；国债 ETF 连续 21 日净申购 <b>103.73 亿</b>；<b>Codex Cloud 手机预览 · 混元 Hypa · OpenAI Agents SDK 原生 Skill/Plugin</b>；古巴断交与安理会 12-29 紧急会议</span></div>
      </div>
      <h3 className="sub" id="fx-matrix">1.1 八种货币常用主要汇率交叉矩阵</h3>
      {/* 【矩阵口径·12-28 晚间】晚间无新 CFETS 中间价，沿用 12-28 09:15 官方值不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>，<strong>12-29 09:15</strong> 发布（1 美元对 <strong>6.7002</strong> 元，较 12-28 调升 15 基点、创 2022-07-11 以来最高；1 欧元对 7.1413 元、100 日元对 4.1174 元、1 港元对 0.85475 元、1 英镑对 8.5492 元、1 澳元对 4.3577 元；新华社 10:30:05 全文、CFETS、上证报与金十/财联社六源一致）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「人民币 1 元对 <strong>1.2057</strong> 澳门元」原始口径（较 12-28 上调 5 点），未推算冒用；10:45 离岸 6.6734、DXY 106.40 与中间价分层不混用。</div>
      {/* 【12-25 A机本期可见排版优化｜速览双值对齐】在 9×9 矩阵上方保留三枚高频货币对胶囊，
          并把每枚胶囊升级为「主数值（加粗等宽）+ 较前值基点（次级小字）」双层对齐排版，
          读者不逐格扫描、也不必回查昨日中间价即可同时看到水平与变动方向。
          复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          tabular-nums 等宽数字、语义色圆点不表示涨跌、无动画、无 WebGL、窄屏自动换行；B 机保留结构只换文案。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">速览·双值</span>
        <span className="css-pill"><i className="css-dot" />USD/CNY <b>6.7002</b><span className="css-note">升 15bp</span></span>
        <span className="css-pill"><i className="css-dot" />CNY/MOP <b>1.2057</b><span className="css-note">官方升 5bp</span></span>
        <span className="css-pill"><i className="css-dot" />100JPY/CNY <b>4.1174</b><span className="css-note">升 176bp</span></span>
        <span className="css-note">12-29 09:15 官方中间价（新华社 10:30:05 全文七项一致） · 10:45 离岸 6.6734 / DXY 106.40 与中间价分层不混用 · 完整 9×9 见下方矩阵</span>
      </div>
      <div className="glass-card css-panel matrix-card">
        {/* 【汇率矩阵·圆角玻璃数据面板】表头磨砂圆角、单元格圆角、行列悬停高亮；数字口径不变，仅改外观 */}
        <div className="matrix-glass">
          <div className="matrix-title"><span className="matrix-title-dot" />常用交叉汇率 · 同日中间价套算</div>
          <div className="table-scroll">
            <table className="fxmatrix"><thead>{fx.filter((r: any) => r.head).map((r: any, i: number) =>
              <tr key={i}>{r.cells.map((c: string, j: number) => <th key={j}><Rich html={c} /></th>)}</tr>)}</thead>
              <tbody>{fx.filter((r: any) => !r.head).map((r: any, i: number) =>
                <tr key={i}>{r.cells.map((c: string, j: number) => j === 0
                  ? <th key={j}><Rich html={c} /></th>
                  : <td key={j}>{c}</td>)}</tr>)}</tbody>
            </table>
          </div>
        </div>
      </div>

      <h3 className="sub" id="q-gold">1.2 黄金 / 纳指 / 标普 现价与变化</h3>
      {/* 【报价口径·12-29 早间可改区】黄金为现货金 19:23:39 带秒快照、美股为 12-24 平安夜提前收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向着色）。美股为 <strong>12-28 周一真实收盘定稿</strong>（新华社 05:43:09 收评：纳指 25,090.63 −96.52/−0.38%；标普 7,418.97 −11.96/−0.16%；道指 50,481.92 −57.23/−0.11%；费半 9,825.07 +81.82/+0.84%；12-25 圣诞与 12-26/27 周末休市）；黄金为<strong>现货金 XAU/USD 10:54:00 新浪 hf_XAU 带秒快照 3,609.06</strong>（+14.61/+0.41%，昨收 3,594.45 由接口字段反推自洽；10:44 快照 3,609.53 属同一盘延续；RSI Monitor UTC 12-28 日收盘 3,609.38 属独立日收盘序列，严格分列不混用）。BTC 10:40 报 49,063.81（+0.83%，场外连续交易快照），不标收盘价。</div>
      {/* 【12-17 B机本期可见优化】行情带收盘定稿静态对勾 em.closed：深色数据带上已收盘指数
          （A/H、纳指、标普）时点文字前置淡青 ✓，与快照/盘中条目的纯文字时点区分，
          与报价卡 .q-badge.settled、时点条 .ss-pill.closed/settled 形成「收盘定稿/快照」跨面板语义一致。
          纯 CSS、无竖条/无动画/无 WebGL，深色带上高对比淡青，窄屏保持行内不换行。
          下方隔夜行情状态胶囊条结构与 .cal-status-strip/.css-pill 类名完整保留、只换文案。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-28 收盘三指数小幅收跌 · 费半 +0.84% V 型</b></span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-29 10:45 盘中 · 沪指 +0.01% · 恒指 +1.07%</b></span>
        <span className="css-pill wait"><i className="css-dot" />跨年 <b>2Y/5Y 拍卖 4.864%/4.888% · CME 1 月加息 82.7%</b></span>
        <span className="css-note">黄金 10:54:00 快照 3,609.06 · BTC 10:40 49,064 · 12-28 VIX 收 15.43 · DXY 10:45 106.40</span>
      </div>
      {/* 【12-27 B机保留口径四态｜12-28 晚间定稿口径】保留四枚胶囊结构与类名，只换晚间时点文案；
          收盘定稿 / 带时点快照 / 盘前待开盘 / 待公布四类口径并列前置。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>美股 12-28 · A 股/港股 12-28 · 黄金 RSI 12-28</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 10:54:00 · BTC 10:40 · DXY 10:45</b></span>
        <span className="css-pill wait"><i className="css-dot" />盘中非收盘 <b>A 股/港股 12-29 10:45（沪指 +0.01% · 恒指 +1.07%）</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>12-29 22:00 房价 · 12-31 纪要与初请</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7002 与离岸 6.6734 分层不混用 · 现货金快照与 RSI UTC 日收序列分列</span>
      </div>
      <div className="quotes">
        {D.quotes.map((q: any, i: number) => {
          /* 【品牌图标 + 金色价格】gold 用金色价格（.price-gold），chg 仍按 q.dir 涨绿跌红 */
          const brand = QUOTE_LOGO[i] || 'gold'
          const inner = <>
            <div className="q-top">
              {/* 【官指宽字标】纳指/标普用加宽徽章承载官方 wordmark，黄金保持方形金币图标 */}
              <span className={`q-logo${brand === 'ixic' || brand === 'spx' ? ' wide' : ''}`}><BrandLogo kind={brand} size={36} /></span>
              <div className="name"><Rich html={q.name} /></div>
            </div>
            <div className={`price ${brand === 'gold' ? 'price-gold' : q.dir || 'down'}`}>{q.price}</div>
            <div className={`chg ${q.dir || 'down'}`}>{q.chg}</div>
          </>
          return tier === 'high'
            ? <GlassCard className="glass-card qcard hoverable" tint={0.72} blur={8} optics={OPT_STRONG} key={i}>{inner}</GlassCard>
            : <div className={`glass-card css-glass qcard hoverable tier-${tier}`} key={i}>{inner}</div>
        })}
      </div>

      {/* 【12-29 A机本期可见排版优化｜隔夜风向四指标等分横排】紧邻三张报价卡下方新增一行四列等分卡片，
          补齐与黄金/纳指/标普三卡互补的四个隔夜基准（道指、费半、纳斯达克中国金龙、VIX），
          读者无需在正文与行情带间反复比对即可一眼确认跨市场广度与波动率方向。
          复用既有 .reopen-grid/.reopen-cell 纯 CSS 四列网格与顶部 2px 渐隐高光线（非左侧竖条）、
          tabular-nums 等宽数字、涨绿跌红、无动画、无 WebGL；桌面四列、820px 以下单列；B 机保留结构只换文案。
          可写/可改：四张卡的时间与指标数值以及涨跌方向类名（up/down）。 */}
      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 道指</span><b>50,481.92</b><em className="down">−57.23 / −0.11% · 12-28 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 费半</span><b>9,825.07</b><em className="up">+81.82 / +0.84% · 尾盘 V 型翻红</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 中概金龙</span><b>5,447.39</b><em className="down">−2.77% · 12-28 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · VIX</span><b>15.43</b><em className="up">+4.12% · 12-28 收盘（非盘中）</em></div>
      </div>
      <h3 className="sub" id="chart-au">1.3 近期走势（真实逐日收盘序列）</h3>
      <div className="charts">
        {/* 【折线说明·12-27 周日】日收盘序列末点为 12-24（黄金 RSI Monitor UTC 12-24 收 3,642.24，与现货 00:44:39 UTC 带秒停盘快照口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，末点 12-28 收 3,609.38）；与上方 10:54:00 现货金带秒快照 3,609.06 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="ix" title="纳斯达克综合 IXIC · 日收盘" desc="新华社/东方财富日 K 单一来源，截至最近交易日 12-28 真实收盘（25,090.63 −0.38%；12-25 圣诞与 12-26/27 周末休市）；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="sp" title="标普500 SPX · 日收盘" desc="新华社/东方财富日 K 单一来源，截至最近交易日 12-28 真实收盘（7,418.97 −0.16%；12-25 圣诞与 12-26/27 周末休市）；折线颜色按区间首末涨跌自动计算：涨绿跌红。" />
      </div>
    </>
  )
}

/* ---------- 主 App ---------- */
export default function App() {
  // 【主题同步到 html】把 edition.theme 同步到 <html>，让 body 背景变量与天体层都随主题切换；
  // 只在 .page 上时 CSS 变量无法向上影响 body，晚间仍会偏暖。此处为唯一主题开关来源。
  useEffect(() => {
    const theme = D.edition?.theme === 'night' ? 'night' : 'morning'
    document.documentElement.classList.toggle('theme-morning', theme === 'morning')
    document.documentElement.classList.toggle('theme-night', theme === 'night')
  }, [])
  const [tab, setTab] = useState('market')
  const [noteOpen, setNoteOpen] = useState(false)
  const [compact, setCompact] = useState(false)
  /* 【阅读密度】三档供用户对比：紧凑/标准/宽松，只改间距与字号，不动内容；localStorage 记忆 */
  const [density, setDensity] = useState<'compact' | 'normal' | 'loose'>(() => {
    const v = localStorage.getItem('dr-density')
    return v === 'compact' || v === 'normal' || v === 'loose' ? v : 'normal'
  })
  const chooseDensity = (v: string | null) => {
    if (!v) return
    const d = v as 'compact' | 'normal' | 'loose'
    setDensity(d); localStorage.setItem('dr-density', d)
  }
  /* 复制反馈】官方 GlassActionButton 的逐字测量对中文会算错宽度裁掉后半截，改用 GlassButton 自管理状态，文字完整且保留真实 promise 反馈 */
  const [copied, setCopied] = useState(false)
  /* 【背景静态开关】关掉光斑动画＝玻璃背后的画面不再变化，引擎静止即停 RAF，最省电；可记住选择 */
  const [stillBg, setStillBg] = useState(false)
  /* 后台标签页暂停光斑动画：不可见时玻璃与光斑都无需重绘，回到前台再恢复 */
  const [pageVisible, setPageVisible] = useState(true)
  useEffect(() => {
    const onVis = () => setPageVisible(!document.hidden)
    document.addEventListener('visibilitychange', onVis)
    return () => document.removeEventListener('visibilitychange', onVis)
  }, [])

  /* 【画质档位】null＝自动（依硬件与实测帧率选档），字符串＝用户手动锁定；localStorage 记忆选择 */
  const [quality, setQuality] = useState<Tier | null>(() => {
    const v = localStorage.getItem('dr-quality')
    return v === 'high' || v === 'mid' || v === 'low' ? v : null
  })
  const [tier, setTier] = useState<Tier>('high')
  /* 【引擎采样加固·可改延时】后台标签页 rAF 会被节流，旧实现在此采样会把自动档永久误判为 low；
     现在隐藏时等回到前台再采样，组件卸载时取消定时器与回调，避免悬挂 Promise 与卸载后 setState。
     可改：260ms 首屏稳定延时、45 帧采样长度（后者在 lib/perf.ts 的 sampleFps 调用处）。 */
  useEffect(() => {
    if (quality) { setTier(quality); return }
    const webgl2 = hasWebGL2()
    const hint = hardwareHint()
    let id = 0, cancelled = false
    const apply = () => {
      if (cancelled || document.hidden) return
      sampleFps(45).then(fps => { if (!cancelled) setTier(decideTier(hint, fps, webgl2)) })
    }
    const onVis = () => {
      if (!document.hidden) {
        document.removeEventListener('visibilitychange', onVis)
        id = window.setTimeout(apply, 260)
      }
    }
    if (document.hidden) document.addEventListener('visibilitychange', onVis)
    else id = window.setTimeout(apply, 260)
    return () => {
      cancelled = true
      window.clearTimeout(id)
      document.removeEventListener('visibilitychange', onVis)
    }
  }, [quality])
  const chooseQuality = (v: string | null) => {
    if (!v || v === 'auto') { localStorage.removeItem('dr-quality'); setQuality(null); return }
    localStorage.setItem('dr-quality', v); setQuality(v as Tier)
  }
  const cfg = TIER_CONFIG[tier]

  /* 搜索层：单层收录全部条目。官方 GlassSearch 仅在 layers.length>1 时冒"层水滴"——
     单层后三个圆点彻底消失、不再持续渲染玻璃水滴，搜索输入与结果列表功能完全保留。
     命中条目后按 value 精确跳到对应条目卡片。可改分组标签/描述文案。 */
  const layers = useMemo<GlassSearchLayer[]>(() => {
    const secNames: Record<string, string> = { ai: 'AI', tech: '科技', fin: '金融', geo: '地缘政治' }
    const all: any[] = []
    // 特辑 16 条纳入搜索（单层，不增加水滴），命中后跳到特辑板块
    if (D.special && D.special.cats) {
      for (const c of D.special.cats) {
        for (const it of c.items) all.push({
          value: 'special', label: it.title.replace(/<[^>]+>/g, ''),
          description: `热点特辑 · ${c.label} · ${it.tag}`,
        })
      }
    }
    for (const key of ['ai', 'tech', 'fin', 'geo']) {
      for (const it of D.sections[key]) all.push({
        value: `it-${key}-${it.idx}`, label: it.title.replace(/<[^>]+>/g, ''),
        description: `第 ${it.idx} 条 · ${secNames[key]}`, keywords: [it.tag],
      })
    }
    for (const it of D.mag7) all.push({
      value: `it-m7-${it.idx}`, label: it.title.replace(/<[^>]+>/g, ''), description: `第 ${it.idx} 家 · 美股七姐妹`,
    })
    if (D.oracle && D.oracle.reports) for (const r of D.oracle.reports) all.push({
      value: 'oracle', label: String(r.title).replace(/<[^>]+>/g, ''),
      description: `数字先知 · ${String(r.subtitle).replace(/<[^>]+>/g, '')}`,
    })
    D.cal.forEach((it: any, i: number) => all.push({
      value: `cal-${i}`, label: String(it.name).replace(/<[^>]+>/g, ''),
      description: `经济日历 · ${String(it.time).replace(/<[^>]+>/g, '')}`,
    }))
    return [{ value: 'all', label: '全部', icon: <span aria-hidden>⌕</span>, items: all }]
  }, [])

  const jumpLock = useRef(0)
  const scrollStopTimer = useRef(0)
  const copyTimer = useRef(0)
  const navSearchRef = useRef<HTMLDivElement>(null)
  /* 【返回顶部】长页滚动超过 700px 才渐显，避免首屏干扰；纯 CSS 玻璃圆钮，零新增 WebGL 画布 */
  const [showBackTop, setShowBackTop] = useState(false)

  /* 【搜索快捷键·⌘K / Ctrl+K】一键聚焦顶部搜索框，键入即检索本期全部条目（官方 GlassSearch 随输入展开结果） */
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        navSearchRef.current?.querySelector('input')?.focus()
      }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [])
  const jump = (id: string) => {
    const el = document.getElementById(id)
    if (el) {
      // 长距离平滑滚动可能持续数秒：不能用固定时长锁 spy，改为「滚动真正停止」才解锁。
      // 每次 scroll 事件把解锁时间往后推 120ms；停下 120ms 后 spy 才恢复，途中不误判。
      jumpLock.current = Number.MAX_SAFE_INTEGER
      clearTimeout(scrollStopTimer.current)
      scrollStopTimer.current = window.setTimeout(() => { jumpLock.current = 0 }, 120)
      // 自己算目标位置精确滚动：scrollIntoView 受 sticky/嵌套影响会停偏（实测差 80px，
      // 导致 spy 把板块判成"未到"而高亮错板块）。158 = .block 的 scroll-margin-top。
      const top = el.getBoundingClientRect().top + window.scrollY - 158
      window.scrollTo({ top, behavior: 'smooth' }); setTab(id)
    }
  }

  /* 【滚动同步导航】当前浏览到哪个板块，顶部导航就高亮哪个；两端一致。
     用 scroll + rAF 节流，取最后一个顶部越过导航线的板块，长页稳定不抖。 */
  useEffect(() => {
    const ids = ['special', 'market', 'ai', 'tech', 'fin', 'geo', 'm7', 'oracle', 'cal']
    let ticking = false
    const sync = () => {
      ticking = false
      if (Date.now() < jumpLock.current) return
      const navLine = 170  // 板块 scroll-margin-top≈158px，判定线取略下方，保证跳转停下后正好高亮目标板块
      let current = ids[0]
      for (const id of ids) {
        const el = document.getElementById(id)
        if (el && el.getBoundingClientRect().top <= navLine) current = id
      }
      // 滚到底时强制高亮最后一个板块
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) current = 'cal'
      setTab(prev => prev === current ? prev : current)
    }
    /* 【阅读进度线】在 scroll 事件里同步写 CSS 变量（不依赖 rAF，避免后台/节流时进度条停更），
       同时更新返回顶部按钮可见性；与 spy 共用同一个滚动监听器，零额外开销。可改：700px 显示阈值。 */
    const updateProgress = () => {
      const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight)
      const progress = Math.min(1, Math.max(0, window.scrollY / maxScroll))
      document.documentElement.style.setProperty('--read-progress', progress.toFixed(4))
      const wantTop = window.scrollY > 700
      setShowBackTop(prev => (prev === wantTop ? prev : wantTop))
    }
    const onScroll = () => {
      updateProgress()
      // 滚动未停就一直延后解锁（含 smooth 长滚动），避免 spy 在半路把高亮改成途经板块
      if (jumpLock.current > 0) {
        clearTimeout(scrollStopTimer.current)
        scrollStopTimer.current = window.setTimeout(() => { jumpLock.current = 0 }, 120)
      }
      if (!ticking) { ticking = true; requestAnimationFrame(sync) }
    }
    window.addEventListener('scroll', onScroll, { passive: true })
    sync()
    updateProgress()
    // 【引擎清理】卸载时一并清掉滚动解锁与「已复制」复位定时器，避免卸载后回调触发
    return () => {
      window.removeEventListener('scroll', onScroll)
      clearTimeout(scrollStopTimer.current)
      clearTimeout(copyTimer.current)
    }
  }, [])

  /* 复制要点：真实 promise 写入剪贴板，成功后自管理「已复制」态，1.8 秒复位；反馈干净不裁字 */
  const copyBrief = async () => {
    /* 【复制要点·12-29 早间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（早间版）2026-12-29｜12-28 美股真实收盘定稿（新华社 05:43:09）：纳指 25,090.63（−0.38%）、标普 7,418.97（−0.16%）、道指 50,481.92（−0.11%）、费半 9,825.07（+0.84%）；12-29 09:15 官方中间价 6.7002（调升 15bp，MOP 官方 1.2057），10:54:00 现货金快照 3,609.06（+14.61/+0.41%），A/H 10:45 盘中沪指 3,554.20（+0.01%）/ 恒指 22,624.08（+1.07%）；2Y/5Y 拍卖得标 4.864%/4.888%、CME 1 月加息 82.7%、12-31 03:00 FOMC 纪要。焦点：OpenAI Codex Cloud 手机预览、腾讯混元 Hypa、OpenAI Agents SDK 原生 Skill/Plugin、腿式机器人出口管制实施、摩尔线程 MTT S6000 与夸娥 3.0、古巴断交与安理会紧急会议。`
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(text)
      else await new Promise<void>((resolve, reject) => {
        try { const ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); ta.remove(); resolve() }
        catch (e) { reject(e) }
      })
      setCopied(true)
      clearTimeout(copyTimer.current)
      copyTimer.current = window.setTimeout(() => setCopied(false), 1800)
    } catch (e) {
      setCopied(false)
    }
  }

  const tabs = [
    { value: 'special', label: '热点特辑' }, { value: 'market', label: '行情面板' }, { value: 'ai', label: 'AI 板块' },
    { value: 'tech', label: '科技板块' }, { value: 'fin', label: '金融与市场' },
    { value: 'geo', label: '地缘政治' }, { value: 'm7', label: '美股七姐妹' },
    { value: 'oracle', label: '数字先知' }, { value: 'cal', label: '经济日历' },
  ]
  /* 【导航·当前板块名】精简显示：序号 + 名称；滚动时随 tab 动态更新 */
  const tabNums: Record<string, string> = { special: '◆', market: '①', ai: '②', tech: '③', fin: '④', geo: '⑤', m7: '⑥', oracle: '⑦', cal: '⑧' }
  const currentTab = tabs.find(t => t.value === tab) ?? tabs[0]
  /* 板块聚焦条：当前板块自动居中。tab 变化或展开时把选中项滚到容器中间，
     移动端可手动左右滑动查看其它板块。 */
  const navTabsRef = useRef<HTMLDivElement>(null)
  const [navExpand, setNavExpand] = useState(false)
  useEffect(() => {
    // 双帧后再量：tab 变化先触发 React 重渲染，选中态要等下一帧才落到 DOM 上
    let raf2 = 0
    const raf1 = requestAnimationFrame(() => {
      raf2 = requestAnimationFrame(() => {
        const c = navTabsRef.current
        if (!c || c.scrollWidth <= c.clientWidth) return
        const btn = c.querySelector('[role="radio"][aria-checked="true"],[data-checked]') as HTMLElement | null
        if (!btn) return
        // 用视口矩形差值精确居中：offsetLeft 相对页面而非滚动容器，会算偏
        const cr = c.getBoundingClientRect(), br = btn.getBoundingClientRect()
        c.scrollTo({ left: c.scrollLeft + (br.left - cr.left) - c.clientWidth / 2 + br.width / 2, behavior: 'smooth' })
      })
    })
    return () => { cancelAnimationFrame(raf1); cancelAnimationFrame(raf2) }
  }, [tab, navExpand])

  // 【主题·早间太阳/晚间月星】theme 由 data.json 的 edition.theme 驱动：morning=暖阳，night=月星（周末版沿用 night）。
  // B 机换周末/晚间版只需把 data.json 的 edition.label/date/time 改成对应文案，组件无需改。
  return (
    <div className={`page${compact ? ' compact' : ''} tier-${tier} density-${density} theme-${D.edition?.theme || 'morning'}`}>
      {/* 【背景·流动光斑】按档位减少数量；用户开启静态背景或页面切到后台时整体暂停，玻璃引擎随之静止停 RAF */}
      <div className={`aurora${stillBg || !pageVisible ? ' still' : ''}`} aria-hidden="true">
        <span className="orb orb-a" /><span className="orb orb-b" /><span className="orb orb-c" />
        {cfg.orbs >= 4 ? <span className="orb orb-d" /> : null}
        {cfg.orbs >= 5 ? <span className="orb orb-e" /> : null}
      </div>
      {/* 【天体氛围·太阳/月亮与星点】纯 DOM span，玻璃引擎能拍到并折射；
          太阳/月星静态定位不旋转（避免用户反感的旋转/大位移）；夜间星点静止不闪烁。
          早上显示暖阳晕、夜间显示月牙+星点；主题由 .theme-morning/.theme-night 控制显隐。 */}
      <div className="celestial" aria-hidden="true">
        <span className="celestial-sun" />
        <span className="celestial-moon" />
        <span className="star star-1" /><span className="star star-2" /><span className="star star-3" />
        <span className="star star-4" /><span className="star star-5" /><span className="star star-6" />
      </div>
      {/* 【当前档位提示】让用户知道自动检测到什么、降档原因，可删 */}
      <div className="tier-note" aria-live="polite">{quality ? '手动' : '自动'}画质：{cfg.label} · {cfg.desc}</div>

      <GlassToaster title="日报" labels={{ less: '收起', clear: '清除' }} maxVisible={3} />

      <div className="wrap">
        {/* 【首屏·标题与元信息】以下文字可按当期日期与行情口径修改 */}
        <header className="hero">
          <GlassCard className="glass-card hero-card" tint={0.66} blur={12} optics={OPT_STRONG}>
            <div className="hero-top">
              <GlassBadge speed={0.45}>DAILY</GlassBadge>
              <span className="hero-kicker">MARKET BRIEF · LIQUID GLASS EDITION</span>
            </div>
            <h1>每日重点资讯<br /><span>与行情日报</span></h1>
            {/* 【首屏·版本标识带】显著展示"早间版/晚间版/周末版"、日期、星期、行情更新时间；文案由 data.json 的 edition 驱动，换期只改数据 */}
            <div className="edition-band">
              {/* 【版本徽章·官方液态玻璃】用 GlassButton asChild 把玻璃落在 span 上（中文不裁字，区别于 GlassActionButton）。
                  material=tinted 从 host 实色底取色，size=sm 32px 行高；点击可跳行情面板，无副作用。 */}
              <GlassButton asChild material="tinted" size="sm" className="edition-badge glass-badge" onClick={() => jump('market')}>
                <span className="edition-badge">
                  {/* 【版本图标·按主题切换】早间=太阳（放射光芒），晚间=月牙+小星；两个 svg 都在 DOM 里，由 CSS 按主题显隐，切换零重渲染 */}
                  <svg className="ico-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round"><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4" /></svg>
                  <svg className="ico-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M20.5 14.2A8.6 8.6 0 0 1 9.8 3.5a8.6 8.6 0 1 0 10.7 10.7z" /><path d="M18 3v3M16.5 4.5h3" /></svg>
                  {/* 【首屏·版本标识文案】从 data.json 的 edition.label 读；早间 MORNING / 晚间 EVENING / 周末 WEEKEND，B 机改 data.json 即可 */}
                  {D.edition?.label || '早间版 · MORNING'}
                </span>
              </GlassButton>
              {/* 【首屏·日期与行情时间】从 data.json 读，换期只改数据不改组件 */}
              <span className="edition-date">{D.edition?.date || '2026年12月9日 · 星期三'}</span>
              <span className="edition-time">{D.edition?.time || '行情更新 10:39 · 北京时间'}</span>
            </div>
            {/* 【首屏版本说明·12-28 晚间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>早间版 · MORNING（工作日）</strong> · 生成日期 2026-12-29（北京时间 10:54）｜收盘定稿口径：人民币 12-29 09:15 官方中间价 6.7002（调升 15bp，创 2022-07-11 以来最高；MOP 官方 1.2057；10:45 离岸 6.6734 与中间价分层）；美股为 12-28 真实收盘定稿（纳指 25,090.63/−0.38%、标普 7,418.97/−0.16%、道指 50,481.92/−0.11%、费半 9,825.07/+0.84%，新华社 05:43:09 确认；12-25 圣诞与 12-26/27 周末休市）；A/H 为 12-29 10:45 盘中快照非收盘（沪指 3,554.20/+0.01%、恒指 22,624.08/+1.07%）；现货金 10:54:00 带秒快照 3,609.06（+0.41%，与 RSI UTC 12-28 日收 3,609.38 分列）、DXY 10:45 106.40、BTC 10:40 49,064 为带时点快照；2Y/5Y 拍卖、12-31 03:00 FOMC 纪要、21:30 初请与 1-1 芯片法案窗口</div>
            <div className="meta">覆盖：汇率矩阵 · 黄金/纳指/标普 · AI · 科技 · 金融市场 · 地缘政治 · 美股七姐妹 · 美国经济数据日历</div>
            <div className="hero-actions">
              <GlassButtonGroup aria-label="首屏快捷导航">
                <GlassButtonGroupItem onClick={() => jump('market')}>行情面板</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => jump('ai')}>AI</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => jump('m7')}>七姐妹</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => jump('cal')}>经济日历</GlassButtonGroupItem>
              </GlassButtonGroup>
              <GlassButton size="sm" material="tinted" className="!bg-slate-900/85 !text-white" onClick={() => setNoteOpen(true)}>口径说明</GlassButton>
            </div>
            {/* 【首屏·阅读与显示设置】密度三档/静态背景/画质/复制，放在首屏不占导航栏；滚动后自然消失 */}
            <div className="hero-controls">
              {/* 【阅读密度·三档方案】紧凑/标准/宽松可在页面上实时切换对比，选最舒服的一档；只改间距字号不改内容 */}
              <GlassSelect aria-label="阅读密度" label="密度" value={density}
                onValueChange={chooseDensity}
                options={[
                  { value: 'compact', label: '紧凑 · 一屏更多' },
                  { value: 'normal', label: '标准 · 默认' },
                  { value: 'loose', label: '宽松 · 更透气' },
                ]} />
              <GlassButtonGroup aria-label="显示与操作">
                {/* 静态背景：光斑停并淡出＝玻璃背后画面不变＝引擎静止停 RAF，卡顿明显缓解；按钮直接标当前状态，切换后一眼可辨 */}
                <GlassButtonGroupItem onClick={() => setStillBg(!stillBg)}>{stillBg ? '◌ 当前静态 · 切动态' : '◎ 当前动态 · 切静态'}</GlassButtonGroupItem>
              </GlassButtonGroup>
              {/* 【画质档位】自动＝按电脑性能实测选择；高/中/低＝手动锁定并记住选择 */}
              <GlassSelect aria-label="画质档位" label="画质" value={quality ?? 'auto'}
                onValueChange={chooseQuality}
                options={[
                  { value: 'auto', label: '自动（推荐）' },
                  { value: 'high', label: TIER_CONFIG.high.label },
                  { value: 'mid', label: TIER_CONFIG.mid.label },
                  { value: 'low', label: TIER_CONFIG.low.label },
                ]} />
              <GlassButton size="sm" material="tinted"
                className={`!text-white copy-btn ${copied ? '!bg-emerald-600' : '!bg-blue-600'}`}
                onClick={copyBrief} aria-live="polite">{copied ? '已复制' : '复制要点'}</GlassButton>
            </div>
          </GlassCard>
        </header>

        {/* 【顶部固定快捷导航】贴顶玻璃条：板块跳转统一在这里，滚动全程可见；窄屏横向滑动。板块名可改 */}
        {/* 【顶部固定导航·精简版】只保留三项：① 当前板块名（点开即切换菜单）② 快速切换入口 ③ 搜索入口；
            当前板块名随滚动动态更新，两端一致。切换用官方 GlassDropdownMenu，点选即跳转。 */}
        <div className="topnav">
          {/* 【阅读进度线·纯 CSS 横向渐变】随滚动由 CSS 变量 --read-progress 驱动，2px 不占布局、无竖条、无动画 */}
          <div className="read-progress" aria-hidden="true" />
          <div className="topnav-card">
            {/* 【板块聚焦条】GlassTabs 官方液态玻璃滑片：切换时滑片折射形变。
                默认只露出当前板块 + 两侧淡出，PC 鼠标移上去横向完全展开，移动端可横向滑动。
                板块文案在上方 tabs 数组里改。 */}
            <div className="nav-tabs" ref={navTabsRef} onMouseEnter={() => setNavExpand(true)} onMouseLeave={() => setNavExpand(false)}>
              <GlassTabs aria-label="板块导航" size="sm" value={tab} className="nav-tabs-inner"
                onValueChange={(v) => { setTab(v); jump(v) }} options={tabs} />
            </div>
            <span className="nav-divider" aria-hidden />
            <div className="nav-search" ref={navSearchRef}>
              <GlassSearch label="搜索本期全部资讯（⌘K / Ctrl+K 快速聚焦）" placeholder="搜索资讯"
                material="tinted" className="!bg-white/85 w-full"
                layers={layers} onAction={(item: any) => jump(item.value)} />
            </div>
          </div>
        </div>

        {/* 口径说明弹窗：标题/描述文字可直接改，内容沿用正文既有口径 */}
        <GlassDialog open={noteOpen} onOpenChange={setNoteOpen}>
          <GlassDialogContent>
            <GlassDialogTitle>本期口径与去重说明</GlassDialogTitle>
            {/* 【口径弹窗·12-28 晚间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              早间版口径：人民币为 <strong>12-29 09:15 央行授权 CFETS 官方中间价 6.7002</strong>（较 12-28 调升 15 基点，创 2022-07-11 以来最高；EUR 7.1413、100JPY 4.1174、HKD 0.85475、GBP 8.5492、AUD 4.3577；MOP 为官方 CNY/MOP 1.2057 原始口径，未推算；新华社 10:30:05 全文、CFETS、上证报与金十/财联社一致；10:45 离岸 6.6734、DXY 106.40 与中间价分层不混用）；黄金为 <strong>现货金 XAU/USD 10:54:00 新浪 hf_XAU 带秒快照 3,609.06</strong>（+14.61/+0.41%，昨收 3,594.45 自洽；10:44 快照 3,609.53 属同盘延续），与 RSI Monitor UTC 日收盘序列（12-28 收 3,609.38，单一来源）分开不混用；BTC 10:40 报 49,063.81（+0.83%，场外连续快照），不标收盘价；A/H 为 <strong>12-29 10:45 盘中快照非收盘</strong>（沪指 3,554.20 +0.01%、深成指 10,303.75 +0.28%、创业板 2,205.96 +0.53%、恒指 22,624.08 +1.07%；12-28 收盘定稿沪指 3,553.67 −0.11%、恒指 22,383.55 −1.38%）；美股为 <strong>12-28 周一真实收盘定稿</strong>（新华社 05:43:09：纳指 25,090.63 −0.38%、标普 7,418.97 −0.16%、道指 50,481.92 −0.11%、费半 9,825.07 +0.84%；12-25 圣诞与 12-26/27 周末休市，不虚构新收盘）；最新初请 18.1 万出自 12-23，下次 12-31 21:30，FOMC 12 月纪要为北京 12-31 03:00。四板块与七姐妹、特辑、oracle 以 <strong>B 机 12-28 晚间版（20:35）</strong>为锚点去重，只写其后新增或收盘定稿，同源数据在面板内只出现一次；四板块本期各核验到 15 条。
            </GlassDialogDescription>
            <GlassDialogFooter>
              <GlassDialogClose variant="solid" value="done">知道了</GlassDialogClose>
            </GlassDialogFooter>
          </GlassDialogContent>
        </GlassDialog>

        <main>
          {/* 【热点特辑】本期新增，独立深色标带 + 液态玻璃分类切换，位于行情面板之前 */}
          <SpecialSection />

          {/* 【行情面板】整块大幅玻璃容器，内部保留深色数据带作为质感锚点 */}
          <section className="block" id="market">
            <div className="glass-card css-panel block-card">
              <div className="block-hd">
                <span className="block-num">①</span>
                <h2>行情面板</h2>
                <span className="badge-cn">主板块</span>
              </div>
              <MarketPanel tier={tier} />
            </div>
          </section>

          {/* 【四大资讯板块】每板块一张玻璃大卡 + 条目玻璃卡片网格（2–3 列） */}
          {[
            { id: 'ai', num: '②', name: 'AI 板块', sub: '重点：AI coding 与具身智能', key: 'ai' },
            { id: 'tech', num: '③', name: '科技板块', sub: 'GPU/显卡 · CPU · 操作系统 · 半导体 · 旗舰终端', key: 'tech' },
            { id: 'fin', num: '④', name: '金融与市场', sub: '', key: 'fin' },
            { id: 'geo', num: '⑤', name: '国际地缘政治', sub: '', key: 'geo' },
          ].map(s => (
            <section className="block" key={s.id}>
              <div id={s.id} className="glass-card css-panel block-card">
                <div className="block-hd">
                  <span className="block-num">{s.num}</span>
                  <h2>{s.name}{s.sub ? <small> · {s.sub}</small> : null}</h2>
                  <span className="badge-cn">{D.sections[s.key].length} 条</span>
                </div>
                {/* 【板块去重说明·12-28 晚间】锚点为 A 机 12-28 早间版（10:55），角标数量从数据实时读取，可随期更新 */}
                <div className="legend">按 B 机 12-28 晚间版（20:35）已推送锚点去重，四板块只写其后新增或收盘定稿（窗口截至 12-29 10:54）；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；古巴断交与安理会紧急会议仅在「国际地缘政治 #1/#2」主叙、长鑫存储移出 1260H 仅在「科技 #4」主叙、摩尔线程 MTT S6000 仅在「科技 #2」主叙、国债 ETF 资金流仅在「金融 #5/#14」主叙，其余板块同主题条目已替换为独立事实、同源不重复计入；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU、操作系统、半导体、旗舰终端分品类。四板块本期各核验到 <strong>15 条</strong>可核验信息，无凑数条目。</div>
                <div className="item-grid">{D.sections[s.key].map((it: any) =>
                  <NewsItem key={it.idx} it={it} id={`it-${s.key}-${it.idx}`} />)}</div>
              </div>
            </section>
          ))}

          {/* 【美股七姐妹】玻璃卡片网格 */}
          <section className="block" id="m7">
            <div className="glass-card css-panel block-card">
              <div className="block-hd">
                <span className="block-num">⑥</span><h2>美股七姐妹</h2><span className="badge-cn">7 家</span>
              </div>
              {/* 【12-22 B机新增｜美股七姐妹风向胶囊条】保留结构与类名，12-28 晚间版只换当期文案，
                  读者无需逐卡翻看即可先看到 12-24 最近收盘与 12-28 盘前七姐妹普遍回调、苹果逆势翻红。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
                  999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。
                  可写/可改：胶囊中的收盘数值与风险提示。 */}
              <div className="cal-status-strip" role="note">
                <span className="css-label">隔夜风向</span>
                <span className="css-pill wait"><i className="css-dot" />七姐妹 <b>12-28 六跌一平（英伟达 +0.01% 唯一收涨）</b></span>
                <span className="css-pill wait"><i className="css-dot" />跌幅居前 <b>特斯拉 −1.95% · Meta −1.06% · 谷歌 −0.94%</b></span>
                <span className="css-pill done"><i className="css-dot" />相对抗跌 <b>亚马逊 −0.06% · 苹果 −0.55% · 微软 −0.62%</b></span>
                <span className="css-note">股价为 12-28 美东周一真实收盘定稿；B 机 12-28 盘前所报苹果 +0.55%、英伟达 −2.78%、特斯拉 −2.25% 均为盘前非收盘价，不作收盘价</span>
              </div>
              {/* 【七姐妹口径·12-28 晚间】股价为 12-24 提前收盘；各卡动态只写 12-28 10:55 之后新增，可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-28 周一真实收盘定稿</strong>（新华社 05:43:09 与东方财富/中国基金报多源一致），各卡「动态」只写 B 机 12-28 晚间版（20:35）之后窗口新增进展，延续事件不重复已推送锚点；谷歌与 Meta 窗口内无本体重大公告已如实标注；盘前涨跌不作为收盘价。</div>
              <div className="item-grid m7-grid">{D.mag7.map((it: any) =>
                <NewsItem key={it.idx} it={it} m7 id={`it-m7-${it.idx}`} />)}</div>
            </div>
          </section>

          {/* 【数字先知】新增板块：基于 digital-oracle 方法论的交易数据概率报告 */}
          <section className="block" id="oracle">
            <div className="glass-card css-panel block-card">
              <div className="block-hd">
                <span className="block-num">⑦</span><h2>数字先知 <small> · 市场定价概率</small></h2><span className="badge-cn">3 报告</span>
              </div>
              <OracleSection />
            </div>
          </section>

          {/* 【经济日历】玻璃大卡内表格，行可定位 */}
          <section className="block" id="cal">
            <div className="glass-card css-panel block-card">
              <div className="block-hd">
                {/* 【本期修正·12-09 B机】项数从数据读取，避免 16 行数据仍写死「15 项」的口径不一致；可随每期数据自动更新 */}
                <span className="block-num">⑧</span><h2>美国关键经济数据日历</h2><span className="badge-cn">{D.cal.length} 项</span>
              </div>
              {/* 【经济日历表格】浅色玻璃表头 + 横向滚动容器（已取消内部滚动与 sticky，避免滚动漏字）。
                  改视觉只动 report.css 的 table.cal 系列，数据与列结构不动。 */}
              {/* 【12-16 A机本期可见优化】日历状态计数胶囊条：把「已公布/待公布」项数前置到表格上方，
                  读者无需逐行扫描即可掌握本期数据进度。纯 CSS、999px 圆角、无左侧竖条、无 WebGL，窄屏自动换行；
                  计数从 data.json 的 D.cal 实时计算，换期无需改结构。 */}
              <div className="cal-status-strip" role="note">
                <span className="css-label">DATA STATUS</span>
                <span className="css-pill done"><i className="css-dot" />已公布 <b>{D.cal.filter((r: any) => !r.pending).length}</b> 项</span>
                <span className="css-pill wait"><i className="css-dot" />待公布 <b>{D.cal.filter((r: any) => r.pending).length}</b> 项</span>
                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-27 周日版只换当期文案，
                    读者不逐行扫描日历即可先看到 12-28 复市与 12-31 初请/FOMC 纪要及 1-2 芯片法案期限。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>12-31 纪要与初请 · 1-1 芯片法案</b></span>
                <span className="css-note">12-29 00:30/02:02 2年期 690 亿与 5年期 700 亿拍卖已落地（得标 4.864%/4.888%，12-29 美东下午 440 亿 7 年期）；12-29 22:00 Case-Shiller/FHFA 房价；12-30 22:45 芝加哥 PMI 与 23:30 EIA；12-31 03:00 FOMC 12 月纪要（12:0 加息 25bp，CME 定价 1 月加息 82.7%）；12-31 21:30 初请（前值 18.1 万/预期 18.5 万）；2027-01-01 芯片法案自动成法窗口；1-5 ISM/JOLTS、1-6 ADP、1-8 非农、1-13 CPI、1-15 零售销售，12 月 PCE 待 BEA 后续公布</span>
              </div>
              <div className="card table-scroll cal-scroll">
                <table className="cal">
                  <thead><tr><th>数据</th><th>公布时间（美东/北京）</th><th>前值</th><th>预期</th><th>公布值</th><th>口径说明</th><th>对经济与市场影响</th><th>来源</th></tr></thead>
                  {/* 【12-10 B机可见优化】「即将公布」行加 soon 标记：静态圆点 + 琥珀色强调条，便于在 16 行日历中一眼定位临近数据；浅色表头/去内部滚动/去 sticky 三件套不动。 */}
                  <tbody>{D.cal.map((r: any, i: number) => (
                    <tr key={i} id={`cal-${i}`} className={r.pending ? (r.name.includes('即将公布') ? 'pending soon' : 'pending') : ''}>
                      {['name', 'time', 'prev', 'expect', 'actual', 'note', 'impact', 'source'].map(k =>
                        <td key={k} className={k === 'source' ? 'src' : ''}><Rich html={r[k]} /></td>)}
                    </tr>
                  ))}</tbody>
                </table>
              </div>
            </div>
          </section>
        </main>

        <footer>
          <div className="glass-card css-panel foot-card">
            {/* 【页脚·12-28 晚间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-29 09:15 官方中间价 6.7002（较 12-28 调升 15bp，创 2022-07-11 以来最高；MOP 官方 1.2057 原始口径；10:45 离岸 6.6734 与中间价分层）；黄金为现货金 XAU/USD「10:54:00 新浪 hf_XAU 带秒快照 3,609.06、+14.61/+0.41%」，与 RSI Monitor UTC 日收盘序列（12-28 收 3,609.38，单一来源）分列不混用；DXY 106.40（10:45）、BTC 49,064（10:40，场外连续）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-29 10:45 盘中快照非收盘（沪指 +0.01%、恒指 +1.07%）；美股为 12-28 真实收盘定稿（纳指 −0.38%、标普 −0.16%、费半 +0.84%）。所有数值源自 12-29 早间核验稿，以 B 机 12-28 晚间版（20:35）为锚点只写其后新增或收盘定稿，同源数据在面板内只出现一次；四板块各 15 条。<br />
            <strong>技术说明</strong>｜本版为 React 19 + Vite 8 + Tailwind v4 工程，玻璃控件与卡片使用 bilalgursen/liquid-glass 官方组件（逐字复制，WebGL2 真实折射引擎）；浅色光斑背景让玻璃透色，无 WebGL2 时自动降级为 CSS 外观。
          </div>
        </footer>
        {/* 【返回顶部】滚动超过 700px 渐显的纯 CSS 磨砂圆钮，点击平滑回顶；无障碍用 tabIndex 控制可达性 */}
        <button type="button" className={`back-top${showBackTop ? ' visible' : ''}`}
          onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
          tabIndex={showBackTop ? 0 : -1} aria-label="返回顶部" title="返回顶部">↑</button>
      </div>
    </div>
  )
}
