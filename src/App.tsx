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
        {/* 【12-23 早间主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把周三早间四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；A 机保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">晚间主线</span>
          <span className="css-pill done"><i className="css-dot" />A/H <b>收盘双涨·沪深京 1.21 万亿</b></span>
          <span className="css-pill done"><i className="css-dot" />人民币 <b>中间价 6.7040 · 在岸 6.6786</b></span>
          <span className="css-pill wait"><i className="css-dot" />美国数据 <b>21:30 初请待公布</b></span>
          <span className="css-pill wait"><i className="css-dot" />假期与地缘 <b>美股提前收市 · 停火首日违约互控</b></span>
          <span className="css-note">四条主线同源归并 · 详见下方 16 条纵深</span>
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
              【12-24 晚间可改区】中间价为 12-24 09:15 官方值 6.7040（升 41bp，晚间沿用不重算）；
              A/H 为 12-24 收盘定稿（em.closed，沪指+0.14%/恒指+0.46%，港股半日市 12:08 收）；
              美股为 12-23 周三收盘（em.closed，纳指+1.14%/标普+0.82%），12-24 提前收市不虚构；
              黄金为 20:31 现货金快照 3,638.55（涨绿）、美元 20:35 报 106.207（−0.15%）；
              第 7 项为 BTC 19:51 报 48,238.9（+3.31%，场外连续交易不带收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7040</b><em>12-24 09:15 · 升 41bp</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,583.72</b><em className="up closed">15:00 收 · +0.14%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,697.41</b><em className="up closed">12:08 收 · +0.46%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,638.55</b><em className="up">20:31 · +0.40%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,028.96</b><em className="up closed">12-23 收 · +1.14%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.207</b><em className="down">20:35 · −0.15%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>48,239</b><em className="up">19:51 · +3.31%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,378.44</b><em className="up closed">12-23 收 · +0.82%</em></span>
            </span>
          ))}
        </div></div>
      </div>

      {/* 【周末休市提示条·12-20 周日版】明示周末休市口径，数据为最近交易日收盘或周末快照。
          本期可见优化：wn-day chip 改为「周日续更 · DAY 2」淡琥珀磨砂胶囊，与周六版一眼区分；纯 CSS、无竖条/无 WebGL。
          可写/可改：wn-txt 文案按当期时段改，wn-chip 为关键时点胶囊；三卡强调色由 CSS 自动处理勿手改。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="weekend-notice" role="note">
        <span className="wn-label">周末休市 · WEEKEND</span>
        <span className="wn-day">周日续更 · DAY 2</span>
        <span className="wn-txt">周日全球主要市场休市，无新中间价与美股收盘：人民币沿用最近交易日官方中间价 <span className="wn-chip">6.7040</span>，A 股/港股/美股为最近交易日收盘，黄金为现货金带时点快照，BTC 为场外连续交易品种。周末续更消息面与下周展望见下方四板块。</span>
        {/* 【12-20 B机本期可见排版优化】wn-next「下周一恢复交易」导航胶囊：淡青绿磨砂与琥珀周末标识形成语义对比，
            纯 CSS、999px、四周细描边、无竖条/WebGL、窄屏换行；文案可改、类名与结构勿删。 */}
        <span className="wn-next">下周一恢复交易 →</span>
      </div>}

      {/* 【交易日行情时点条·12-24 晚间】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-23 收盘（settled）/ A-H 12-24 收盘（closed）/ 本周焦点。
          【12-24 晚间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">交易日 · 晚间</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7040（晚间沿用）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>20:31 快照</b><em>3,638.55 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-23 收盘</b><em>25,028.96 / 7,378.44</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>15:00 / 12:08 收盘</b><em>沪指 3,583.72 · 恒指 22,697.41</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>平安夜缩短周</b><em>21:30 初请 · 美股提前3小时收盘 · 12-25 休市</em></span>
        </span>
      </div>
      {/* 【12-23 A机本期可见排版优化｜今日关键时点胶囊条】在时点条与焦点三卡之间前置一行当日节奏胶囊，
          读者不逐块翻看即可先看到中间价、黄金快照、PCE 与假期提前收盘四个关键时点。
          复用既有 .cal-status-strip/.css-pill 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；B 机保留结构只换文案。 */}
      {/* 【12-24 B机晚间可改区】保留 A 机「今日时点」胶囊条结构与类名，只换晚间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞缩短周说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">晚间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7040</b></span>
        <span className="css-pill done"><i className="css-dot" />15:00/12:08 <b>A/H 收盘双涨</b></span>
        <span className="css-pill done"><i className="css-dot" />20:31 <b>现货金 3,638.55</b></span>
        <span className="css-pill done"><i className="css-dot" />19:51 <b>BTC 48,239</b></span>
        <span className="css-pill wait"><i className="css-dot" />21:30 <b>当周初请失业金待公布</b></span>
        <span className="css-note">平安夜缩短周 · 12-25 港美股全天休市 · 12-23 美股收创两周新高</span>
      </div>
      {/* 【12-24 A机本期可见排版优化｜假期时段胶囊条】平安夜跨市场交易时段错位最复杂，
          在今日时点条与焦点三卡之间前置一行「假期时段」胶囊，把港股半日市、美股提前收市、
          12-25 全天休市与 CME 暂停四项一次说清。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
          999px 圆角、四周细描边（非左侧竖条）、语义色圆点只区分信息类型不表示涨跌、无动画、
          无 WebGL、窄屏自动换行；B 机晚间保留结构只换文案。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">假期时段</span>
        <span className="css-pill done"><i className="css-dot" />12-24 <b>港股半日市 / A 股均已收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-24 <b>美股 13:00 ET 提前收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25 <b>港美股/CME 全天休市</b></span>
        <span className="css-note">对应北京 12-25 02:00 美股提前收市 · 20:40 盘前期指涨 0.18%–0.20%，节前薄流动性易放大汇率与商品波动</span>
      </div>
      {/* 【今日焦点·12-24 B机晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦 A/H 地量收盘双涨与人民币即期分层、黄金/美元/BTC 晚间快照、AI coding/具身与停火首日摩擦。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">A/H 收盘</span><span className="focus-txt">沪指 <b className="up">3,583.72（+0.14%）</b>、深成指 <b className="up">+0.39%</b>、创业板 <b className="up">+0.48%</b>、科创50 <b className="up">+1.35%</b>；恒指 <b className="up">22,697.41（+0.46%）</b>、恒科 <b className="up">+0.81%</b>；沪深京成交约 <b>1.21 万亿</b>处年内低位，机器人 <b className="up">+4.94%</b> 领涨</span></div>
<div className="focus-chip"><span className="focus-tag">汇率与商品</span><span className="focus-txt">中间价 <b>6.7040（升 41bp）</b>晚间沿用；20:35 在岸 <b className="up">6.6786（−0.38%）</b>、美元 <b>106.207（−0.15%）</b>；现货金 <b className="up">3,638.55（20:31 +0.40%）</b>、BTC <b className="up">48,239（19:51 +3.31%）</b>；美股 12-23 纳指 <b className="up">+1.14%</b>，21:30 初请待公布</span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>Claude Code 跨项目通信</b>、<b>Ling-Harness</b> 评测门禁与 <b>XR-Harness / LightManip-0</b> 具身落地；俄乌首轮停火首日出现 <b>346 起违约互控</b>，S.6088 参众零反对通过后待行政签署</span></div>
      </div>
      <h3 className="sub" id="fx-matrix">1.1 八种货币常用主要汇率交叉矩阵</h3>
      {/* 【矩阵口径·12-24 晚间】晚间沿用当日 09:15 官方中间价不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>，<strong>12-24 09:15</strong> 发布（1 美元对 <strong>6.7040</strong> 元，较 12-23 调升 41 基点、升值至 2022-07-11 以来最高；1 欧元对 7.1581 元、100 日元对 4.1447 元、1 港元对 0.85545 元、1 英镑对 8.5509 元、1 澳元对 4.3603 元；新华社、中国经济网、上证报、中国货币网、金十、同花顺多源一致）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「人民币 1 元对 <strong>1.2047</strong> 澳门元」原始口径，未推算冒用。</div>
      {/* 【12-21 A机本期可见排版优化｜常用货币对速览】在 9×9 矩阵上方前置三枚高频货币对胶囊，读者不逐格扫描即可先看关键值。
          复用既有 .cal-status-strip/.css-pill 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字 tabular-nums、
          语义色圆点只区分数据类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构与类名，只换当期数值与文案。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">速览</span>
        <span className="css-pill"><i className="css-dot" />USD/CNY <b>6.7040</b></span>
        <span className="css-pill"><i className="css-dot" />CNY/MOP <b>1.2047</b></span>
        <span className="css-pill"><i className="css-dot" />100JPY/CNY <b>4.1447</b></span>
        <span className="css-note">12-24 09:15 官方中间价（升 41bp，晚间沿用不重算） · 20:35 在岸即期 6.6786（−0.38%）与中间价分层 · 完整 9×9 见下方矩阵</span>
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
      {/* 【报价口径·12-24 晚间可改区】黄金为现货金 20:31 带时点快照、美股为 12-23 周三收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向）。美股为最近交易日 <strong>12-23 周三收盘</strong>（纳指 25,028.96 +282.98/+1.14%；标普 7,378.44 +60.37/+0.82%；道指 50,106.46 +325.23/+0.65%；费半 9,831.26 +1.75%；新华社/东财/westock/财联社多源一致，美东 16:00＝北京 12-24 05:00，三大指数创至少两周新高；12-24 美股提前至美东 13:00 收盘、12-25 休市，盘前期指涨 0.18%–0.20%，不虚构 12-24 收盘）；黄金为<strong>现货金 XAU/USD</strong> <strong>20:31:04 快照 3,638.55</strong>（+14.34/约 +0.40%，由涨跌额反推前收约 3,624.21；金投网欧盘晚评 3,654.88、中新经纬盘前 3,616.87/−0.24%、财联社盘前 3,639.20/+0.41% 等源/时点分歧如实列出；与下方 RSI Monitor UTC 12-23 日收盘 3,613.19 序列口径不同不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>
      {/* 【12-17 B机本期可见优化】行情带收盘定稿静态对勾 em.closed：深色数据带上已收盘指数
          （A/H、纳指、标普）时点文字前置淡青 ✓，与快照/盘中条目的纯文字时点区分，
          与报价卡 .q-badge.settled、时点条 .ss-pill.closed/settled 形成「收盘定稿/快照」跨面板语义一致。
          纯 CSS、无竖条/无动画/无 WebGL，深色带上高对比淡青，窄屏保持行内不换行。
          下方隔夜行情状态胶囊条结构与 .cal-status-strip/.css-pill 类名完整保留、只换文案。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-24 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-23 收盘定稿</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>20:31 3,638.55</b></span>
        <span className="css-note">沪深京 1.21 万亿 · 费半 +1.75% · 美元 106.207 · BTC 48,239 · 今晚 21:30 初请与美股提前收市为关键变量</span>
      </div>
      {/* 【12-24 B机本期可见排版优化｜口径三态升级为「口径四态」节前收市速览】在报价卡前原三态条内
          新增第 4 枚「节前收市」胶囊，把平安夜跨市场收市时钟（北京 12-25 02:00 美股提前收市、
          12-25 港美股/CME 全天休市）与「收盘定稿 / 带时点快照 / 待公布」并列前置；读者无需在
          假期时段条与日历间来回翻找即可确认下一收市节点。复用既有 .cal-status-strip/.css-pill
          纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、语义色圆点只区分数据类型不表示涨跌、
          无动画、无 WebGL、窄屏自动换行；A 机下期保留结构只换文案。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A/H 12-24 · 美股 12-23</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 20:31 · 美元 20:35 · BTC 19:51</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>21:30 初请 · 22:30 库克 · 12-30 纪要</b></span>
        <span className="css-pill wait"><i className="css-dot" />节前收市 <b>北京 12-25 02:00 美股提前收 · 12-25 全天休市</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7040 与在岸即期 6.6786 分层不混用</span>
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

      <h3 className="sub" id="chart-au">1.3 近期走势（真实逐日收盘序列）</h3>
      <div className="charts">
        {/* 【折线说明·12-24 晚间】日收盘序列末点为 12-23（黄金 RSI Monitor UTC 12-23 收 3,613.19，与现货昨收口径不同）；与上方 20:31 带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-23 收 3,613.19）；与上方 20:31 现货金现价快照 3,638.55 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="ix" title="纳斯达克综合 IXIC · 日收盘" desc="截至最近交易日 12-23 周三收盘（25,028.96 +1.14%，创至少两周新高）；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="sp" title="标普500 SPX · 日收盘" desc="截至最近交易日 12-23 周三收盘（7,378.44 +0.82%，创至少两周新高）；折线颜色按区间首末涨跌自动计算：涨绿跌红。" />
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
    /* 【复制要点·12-24 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版）2026-12-24｜USD/CNY 12-24 官方中间价 6.7040（升 41bp，晚间沿用；MOP 1.2047），20:35 在岸 6.6786（−0.38%）；A/H 收盘：沪指 3,583.72（+0.14%）、深成指 +0.39%、创业板 +0.48%、科创50 +1.35%、恒指 22,697.41（+0.46%）、恒科 +0.81%，沪深京成交约 1.21 万亿；美股 12-23 最近收盘：纳指 25,028.96（+1.14%）、标普 7,378.44（+0.82%）、费半 +1.75%，12-24 盘前期指涨 0.18%–0.20%；现货黄金 3,638.55（20:31 快照 +0.40%）、美元 106.207（−0.15%）、BTC 48,239（19:51 +3.31%）、10Y 美债约 5.01%–5.038%。焦点：今晚 21:30 初请待公布、美股 13:00 ET 提前收市、Claude Code 跨项目通信与 XR-Harness/LightManip-0 具身落地、俄乌停火首日 346 起违约互控。`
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
            {/* 【首屏版本说明·12-24 晚间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版（交易日）</strong> · 生成日期 2026-12-24（北京时间）｜行情截止：人民币为 12-24 09:15 官方中间价 6.7040（升 41bp，晚间沿用不重算，MOP 官方 1.2047；20:35 在岸 6.6786/−0.38% 与中间价分层）；A/H 为 12-24 收盘定稿（沪指 3,583.72/+0.14%、深成指 +0.39%、创业板 +0.48%、科创50 +1.35%、恒指 22,697.41/+0.46%、恒科 +0.81%，港股半日市 12:08 收）；美股为 12-23 周三真实收盘（纳指 25,028.96/+1.14%、标普 7,378.44/+0.82%、费半 +1.75%），12-24 美东 13:00 提前收市、12-25 休市，盘前期指涨 0.18%–0.20% 不虚构当日收盘；现货金 20:31 快照 3,638.55、美元 20:35 报 106.207、BTC 19:51 报 48,239 均为带时点快照；今晚 21:30 待公布当周初请失业金与续请</div>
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
            {/* 【口径弹窗·12-24 晚间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版口径：人民币为 <strong>12-24 09:15 央行授权 CFETS 官方值 6.7040</strong>（较 12-23 调升 41 基点、升值至 2022-07-11 以来最高，晚间沿用不重算；MOP 为官方 1.2047 原始口径，未推算；20:35 在岸 USD/CNY 6.6786 −0.38%、离岸 6.6811 −0.39% 为即期快照，与中间价分层不混用）；黄金为 <strong>现货金 XAU/USD</strong>「20:31:04 快照 3,638.55，+14.34/约 +0.40%，前收由涨跌额反推约 3,624.21；金投网欧盘晚评 3,654.88、中新经纬盘前 3,616.87/−0.24%、财联社盘前 3,639.20/+0.41% 为分歧源」，与 RSI Monitor UTC 日收盘序列（12-23 收 3,613.19，单一来源）分开不混用，公开源刷新约 1–3 分钟非逐笔秒级；COMEX 期货价仅在金融板块作期货说明；美元指数 20:35:34 报 106.2070（−0.15%，FXStreet 约 106.25 同向）、BTC MEXC 19:51:21 报 48,238.9（+3.31%，CoinGlass 19:31 报 48,286.3/+2.44% 同向）均为带时点值，场外品种不标为收盘价；A/H 为 <strong>12-24 收盘定稿</strong>（沪指 3,583.72 +0.14%、深成指 10,478.06 +0.39%、创业板 2,238.04 +0.48%、科创50 1,263.06 +1.35%、恒指 22,697.41 +0.46%、恒科 3,621.78 +0.81%，港股半日市 12:08 收，沪深京成交约 12,060 亿元）；美股为 <strong>12-23 周三真实收盘</strong>（纳指 25,028.96 +1.14%、标普 7,378.44 +0.82%、道指 50,106.46 +0.65%、费半 +1.75%），12-24 盘前期指涨 0.18%–0.20%，美东 13:00 提前收盘、12-25 休市，不虚构 12-24 收盘；21:30 当周初请/续请与 22:30 库克讲话尚未公布，仅列市场预期。四板块以 <strong>A 机 12-24 早间版（11:05）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次。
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
                  <span className="badge-cn">15 条</span>
                </div>
                {/* 【板块去重说明·12-24 晚间】锚点为 A 机 12-24 早间版（11:05），可随期更新 */}
                <div className="legend">按 A 机 12-24 早间版（11:05）已推送锚点去重，四板块只写早间之后的新增进展或 12-24 收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU/DCU、操作系统、半导体、旗舰终端分品类，同源事件只在一处出现。</div>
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
              {/* 【12-22 B机新增｜美股七姐妹风向胶囊条】保留结构与类名，12-24 早间版只换当期文案，
                  读者无需逐卡翻看即可先看到 12-23 收盘芯片反弹与政策待定口径。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
                  999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。
                  可写/可改：胶囊中的收盘数值与风险提示。 */}
              <div className="cal-status-strip" role="note">
                <span className="css-label">盘前风向</span>
                <span className="css-pill done"><i className="css-dot" />费半 <b>+1.75%</b></span>
                <span className="css-pill done"><i className="css-dot" />英伟达 <b>+4.36% · 盘后 −0.03%</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-23 收盘定稿</b></span>
                <span className="css-note">12-24 盘前期指涨 0.18%–0.20%，美东 13:00 提前收市；S.6088 参众零反对通过待行政签署，各卡股价为 12-23 最近收盘</span>
              </div>
              {/* 【七姐妹口径·12-24 晚间】股价为 12-23 周三收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-23 周三真实收盘</strong>（美东 16:00＝北京 12-24 05:00；westock-data 与公开行情双源一致），各卡「动态」只写 A 机 12-24 早间版（11:05）之后的新增进展与盘前变动，延续事件不重复已推送锚点；窗口内无实质本体公告的公司已如实标注。</div>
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
                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-24 早间版只换当期文案，
                    读者不逐行扫描日历即可先看到 PCE/GDP 已公布、今晚初请与 12-30 FOMC 纪要、12-25 休市。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机 12-24 晚间保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>今晚21:30 初请 · 12-30 纪要</b></span>
                <span className="css-note">截至 20:40：12-23 核心 PCE 3.4% / GDP 4.3% / 耐用品 −1.5% / 新屋销售 −11.1% 已公布；12-24 21:30 初请/续请（预期 18.4–18.8 万 / 约 169.9 万）与 22:30 库克讲话待公布；12-24 提前收盘、12-25 休市，12-28 起恢复常规数据</span>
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
            {/* 【页脚·12-24 晚间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-24 09:15 官方中间价 6.7040（较 12-23 升 41bp，晚间沿用不重算；MOP 官方 1.2047 原始口径），20:35 在岸即期 6.6786（−0.38%）与中间价分层；黄金为现货金 XAU/USD「20:31:04 快照 3,638.55、约 +0.40%」，与 RSI Monitor UTC 日收盘序列（12-23 收 3,613.19，单一来源）分开不混用；美元 20:35 报 106.207（−0.15%）、BTC 19:51 报 48,238.9（+3.31%）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-24 收盘定稿（沪指 3,583.72 +0.14%、恒指 22,697.41 +0.46%，港股半日市 12:08 收），美股为 12-23 周三真实收盘（纳指 +1.14%、标普 +0.82%），12-24 美东 13:00 提前收市、12-25 休市不虚构当日收盘，今晚 21:30 初请尚未公布。所有数值源自 12-24 晚间核验稿，以 A 机 12-24 早间版（11:05）为锚点只写新增或收盘定稿，同源数据在面板内只出现一次。<br />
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
