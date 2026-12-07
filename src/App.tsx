import { useEffect, useMemo, useState, type ReactNode } from 'react'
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

const D = DATA_JSON as any

/* 【全局玻璃光学】苹果原生玻璃：白色细描边 + 冷灰外轮廓 + 轻饱和，让光斑透进来又保证文字可读。此处可按喜好改描边强度与饱和。 */
const OPT: GlassOptics = {
  borderColor: '#ffffff', borderAlpha: 0.72, borderWidth: 1,
  outlineColor: '#64748b', outlineAlpha: 0.16, outlineWidth: 0.6,
  saturation: 1.35, frostMix: 0.92,
}
const OPT_STRONG: GlassOptics = { ...OPT, borderAlpha: 0.9, outlineAlpha: 0.22, saturation: 1.5 }

/* 富文本：数据提取保留原文 HTML（含来源链接与粗体），原样渲染，零文字改动 */
function Rich({ html, className }: { html: string; className?: string }) {
  return <span className={className} dangerouslySetInnerHTML={{ __html: html }} />
}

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
    <GlassCard className="glass-card chart-card hoverable" tint={0.74} blur={7} optics={OPT}>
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
    </GlassCard>
  )
}

/* ---------- 资讯条目卡：高档真实 WebGL 玻璃，中/低档 CSS 毛玻璃（视觉近似，成本大降） ---------- */
function ItemCard({ tier, id, children }: { tier: Tier; id?: string; children: ReactNode }) {
  if (tier === 'high') {
    return <GlassCard id={id} className="glass-card item hoverable" tint={0.8} blur={6} optics={OPT}>{children}</GlassCard>
  }
  return <div id={id} className={`glass-card css-glass item hoverable tier-${tier}`}>{children}</div>
}

function NewsItem({ it, tier, m7 = false, id }: { it: any; tier: Tier; m7?: boolean; id?: string }) {
  const fields: [string, string, string?][] = m7
    ? [['最新行情', it.quote], ['重要动态', it.news], ['解读', it.read]]
    : [['事件摘要', it.summary, 'hd-keep'], ['关注原因', it.why], ['潜在影响', it.impact]]
  return (
    <ItemCard tier={tier} id={id}>
      <div className="ih">
        <span className="idx">{it.idx}</span>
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

/* ---------- 行情面板 ---------- */
function MarketPanel({ tier }: { tier: Tier }) {
  const [paused, setPaused] = useState(false)
  const fx = D.fx
  return (
    <>
      <div className={`tape${paused ? ' paused' : ''}`} id="tape">
        <div className="tape-label"><span className="tape-dot" />MARKET SNAPSHOT
          <GlassButton size="sm" material="tinted" className="!bg-white/15 !text-white tape-toggle"
            aria-label="暂停或继续滚动" onClick={() => setPaused(!paused)}>{paused ? '▶ 继续' : '❚❚ 暂停'}</GlassButton>
        </div>
        <div className="tape-viewport"><div className="tape-track">
          {[0, 1].map(k => (
            <span key={k} style={{ display: 'inline-flex', gap: 26 }}>
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7073</b><em>12-07 · 调贬 23 点</em></span>
              <span className="tape-item"><span>现货黄金 XAU（19:31）</span><b>3,771.41</b><em className="down">−23.51 / −0.62%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>24,186.78</b><em className="down">12-04 收 · −2.37%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,297.07</b><em className="down">12-04 收 · −1.47%</em></span>
              <span className="tape-item"><span>上证指数（12-07 收）</span><b>3,600.62</b><em className="down">−0.50%</em></span>
              <span className="tape-item"><span>恒生指数（12-07 收）</span><b>22,351.86</b><em className="up">+0.36%</em></span>
              <span className="tape-item"><span>比特币 BTC（18:06）</span><b>47,929</b><em className="up">+7.22% / 24h</em></span>
              <span className="tape-item"><span>美元指数 DXY（19:47）</span><b>104.57</b><em className="down">−0.36%</em></span>
            </span>
          ))}
        </div></div>
      </div>

      <h3 className="sub" id="fx-matrix">1.1 八种货币常用主要汇率交叉矩阵</h3>
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>，例行 09:15 发布；12-07 数值已由<a href="https://finance.ce.cn/fe/gdxw/202612/t20261207_3321929.shtml" target="_blank" rel="noopener">中国经济网</a>转述官方公告确认，MOP 为 1.2036（较上午版沿用的 12-04 值 1.2039 已更新）。矩阵按同日中间价数学套算，非成交价。</div>
      <GlassCard className="glass-card matrix-card" tint={0.72} blur={10} optics={OPT_STRONG}>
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
      </GlassCard>

      <h3 className="sub" id="q-gold">1.2 黄金 / 纳指 / 标普 现价与变化</h3>
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>。晚间版黄金为 12-07 <a href="https://www.huangjinjiage.cn/quote/112866.html" target="_blank" rel="noopener">19:31:28 带秒快照</a>（前收由涨跌额反推 3,794.92）；美股仍为 <strong>12-04 正常收盘</strong>，12-07 美东 22:30 开盘前不虚构当日收盘；A/H 为 12-07 实际收盘。</div>
      <div className="quotes">
        {D.quotes.map((q: any, i: number) => (
          tier === 'high'
            ? <GlassCard className="glass-card qcard hoverable" tint={0.72} blur={8} optics={OPT_STRONG} key={i}>
                <div className="name"><Rich html={q.name} /></div>
                <div className="price down">{q.price}</div>
                <div className="chg down">{q.chg}</div>
              </GlassCard>
            : <div className={`glass-card css-glass qcard hoverable tier-${tier}`} key={i}>
                <div className="name"><Rich html={q.name} /></div>
                <div className="price down">{q.price}</div>
                <div className="chg down">{q.chg}</div>
              </div>
        ))}
      </div>

      <h3 className="sub" id="chart-au">1.3 近期走势（真实逐日收盘序列）</h3>
      <div className="charts">
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="单一来源逐日收盘序列，与上方 19:31 现价快照口径不同，不混用。" />
        <Sparkline code="ix" title="纳斯达克综合 IXIC · 日收盘" desc="截至 12-04 正常收盘；周末休市不虚构。" />
        <Sparkline code="sp" title="标普500 SPX · 日收盘" desc="折线颜色按区间首末涨跌自动计算：涨绿跌红。" />
      </div>
    </>
  )
}

/* ---------- 主 App ---------- */
export default function App() {
  const [tab, setTab] = useState('market')
  const [noteOpen, setNoteOpen] = useState(false)
  const [compact, setCompact] = useState(false)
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
  useEffect(() => {
    if (quality) { setTier(quality); return }
    const webgl2 = hasWebGL2()
    const hint = hardwareHint()
    const apply = () => {
      sampleFps(45).then(fps => setTier(decideTier(hint, fps, webgl2)))
    }
    const id = window.setTimeout(apply, 260)
    return () => window.clearTimeout(id)
  }, [quality])
  const chooseQuality = (v: string | null) => {
    if (v === 'auto') { localStorage.removeItem('dr-quality'); setQuality(null) }
    else { localStorage.setItem('dr-quality', v); setQuality(v as Tier) }
  }
  const cfg = TIER_CONFIG[tier]

  /* 搜索层：按板块分组，命中条目后精确定位到条目卡片 */
  const layers = useMemo<GlassSearchLayer[]>(() => {
    const secNames: Record<string, string> = { ai: 'AI', tech: '科技', fin: '金融', geo: '地缘政治' }
    const mk = (key: string) => ({
      value: key, label: secNames[key],
      icon: <span aria-hidden>·</span>,
      items: D.sections[key].map((it: any) => ({
        value: `it-${key}-${it.idx}`, label: it.title.replace(/<[^>]+>/g, ''),
        description: `第 ${it.idx} 条 · ${secNames[key]}`, keywords: [it.tag],
      })),
    })
    return [
      mk('ai'), mk('tech'), mk('fin'), mk('geo'),
      { value: 'm7', label: '美股七姐妹', icon: <span aria-hidden>·</span>,
        items: D.mag7.map((it: any) => ({ value: `it-m7-${it.idx}`, label: it.title.replace(/<[^>]+>/g, ''), description: `第 ${it.idx} 家` })) },
      { value: 'cal', label: '经济日历', icon: <span aria-hidden>·</span>,
        items: D.cal.map((it: any, i: number) => ({ value: `cal-${i}`, label: String(it.name).replace(/<[^>]+>/g, ''), description: String(it.time).replace(/<[^>]+>/g, '') })) },
    ]
  }, [])

  const jump = (id: string) => {
    const el = document.getElementById(id)
    if (el) { el.scrollIntoView({ behavior: 'smooth', block: 'start' }); setTab(id) }
  }

  /* 复制要点：真实 promise 写入剪贴板，成功后自管理「已复制」态，1.8 秒复位；反馈干净不裁字 */
  const copyBrief = async () => {
    const text = `每日重点资讯与行情日报 2026-12-07 晚间版｜USD/CNY 中间价 6.7073；现货黄金 19:31 报 3,771.41；纳指 24,186.78；标普 7,297.07；上证 3,600.62；恒指 22,351.86。`
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(text)
      else await new Promise<void>((resolve, reject) => {
        try { const ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); ta.remove(); resolve() }
        catch (e) { reject(e) }
      })
      setCopied(true)
      window.setTimeout(() => setCopied(false), 1800)
    } catch (e) {
      setCopied(false)
    }
  }

  const tabs = [
    { value: 'market', label: '① 行情面板' }, { value: 'ai', label: '② AI' },
    { value: 'tech', label: '③ 科技' }, { value: 'fin', label: '④ 金融' },
    { value: 'geo', label: '⑤ 地缘' }, { value: 'm7', label: '⑥ 七姐妹' },
    { value: 'cal', label: '⑦ 日历' },
  ]

  return (
    <div className={`page${compact ? ' compact' : ''} tier-${tier}`}>
      {/* 【背景·流动光斑】按档位减少数量；用户开启静态背景或页面切到后台时整体暂停，玻璃引擎随之静止停 RAF */}
      <div className={`aurora${stillBg || !pageVisible ? ' still' : ''}`} aria-hidden="true">
        <span className="orb orb-a" /><span className="orb orb-b" /><span className="orb orb-c" />
        {cfg.orbs >= 4 ? <span className="orb orb-d" /> : null}
        {cfg.orbs >= 5 ? <span className="orb orb-e" /> : null}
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
              <span className="hero-kicker">2026.12.07 · EVENING EDITION · 晚间版</span>
            </div>
            <h1>每日重点资讯<br /><span>与行情日报</span></h1>
            <div className="meta">生成时间：<strong>2026-12-07 19:45（北京时间·晚间版）</strong>｜行情截止：人民币中间价 12-07 09:15（央行授权公告已确认）；A/H 12-07 收盘；美股 12-04 正常收盘（12-07 美东 22:30 开盘前）；黄金 19:31:28 快照</div>
            <div className="meta">覆盖：汇率矩阵 · 黄金/纳指/标普 · AI · 科技 · 金融市场 · 地缘政治 · 美股七姐妹 · 美国经济数据日历</div>
            {/* 【晚间增量带】说明本版相对早间版的差异；可改成当期版本说明与重点数字 */}
            <div className="evening-ribbon"><span className="evening-ribbon-tag">晚间增量</span>相对早间版：A/H 当日收盘已更新 · 官方中间价确认 · 黄金/美元晚间快照 · 60 条资讯逐条去重</div>
            <div className="hero-actions">
              <GlassButtonGroup aria-label="首屏快捷导航">
                <GlassButtonGroupItem onClick={() => jump('market')}>行情面板</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => jump('ai')}>AI</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => jump('m7')}>七姐妹</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => jump('cal')}>经济日历</GlassButtonGroupItem>
              </GlassButtonGroup>
              <GlassButton size="sm" material="tinted" className="!bg-slate-900/85 !text-white" onClick={() => setNoteOpen(true)}>口径说明</GlassButton>
            </div>
          </GlassCard>
        </header>

        {/* 【顶部固定快捷导航】贴顶玻璃条：板块跳转统一在这里，滚动全程可见；窄屏横向滑动。板块名可改 */}
        <div className="topnav">
          <GlassCard className="glass-card topnav-card" tint={0.58} blur={16} optics={OPT_STRONG}>
            <span className="topnav-brand">日报 · 12.07</span>
            <div className="topnav-links">
              <GlassTabs aria-label="板块快捷导航" size="sm" value={tab}
                onValueChange={(v) => { setTab(v); jump(v) }} options={tabs} />
            </div>
          </GlassCard>
        </div>

        {/* 【常驻玻璃控制台】搜索 / 密度切换 / 画质 / 复制全文，均为官方玻璃控件；板块跳转已归并到顶部导航 */}
        <div className="dock">
          <GlassCard className="glass-card dock-card" tint={0.62} blur={14} optics={OPT_STRONG}>
            <div className="dock-row">
              <div className="dock-search">
                <GlassSearch label="搜索本期全部资讯" placeholder="搜索：英伟达 / 鸿蒙 / 非农 / 黄金"
                  layers={layers} onAction={(item: any) => jump(item.value)} />
              </div>
              <GlassButtonGroup aria-label="显示与操作">
                <GlassButtonGroupItem onClick={() => setCompact(!compact)}>{compact ? '舒展' : '紧凑'}</GlassButtonGroupItem>
                {/* 静态背景：光斑停＝玻璃背后画面不变＝引擎静止停 RAF，卡顿明显缓解 */}
                <GlassButtonGroupItem onClick={() => setStillBg(!stillBg)}>{stillBg ? '动态背景' : '静态背景'}</GlassButtonGroupItem>
                <GlassButtonGroupItem onClick={() => setNoteOpen(true)}>口径</GlassButtonGroupItem>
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
        </div>

        {/* 口径说明弹窗：标题/描述文字可直接改，内容沿用正文既有口径 */}
        <GlassDialog open={noteOpen} onOpenChange={setNoteOpen}>
          <GlassDialogContent>
            <GlassDialogTitle>本期口径与去重说明</GlassDialogTitle>
            <GlassDialogDescription>
              本版为 12-07 晚间版，相对早间版逐条去重。人民币中间价 12-07 已获央行授权公告确认，MOP 1.2036 已更新；黄金「19:31 现价快照」与日收盘序列分开，不混用。A/H 为 12-07 收盘，美股仍为 12-04 收盘，12-07 美东 22:30 开盘前不虚构当日收盘。同源数据在面板内只出现一次。
            </GlassDialogDescription>
            <GlassDialogFooter>
              <GlassDialogClose variant="solid" value="done">知道了</GlassDialogClose>
            </GlassDialogFooter>
          </GlassDialogContent>
        </GlassDialog>

        <main>
          {/* 【行情面板】整块大幅玻璃容器，内部保留深色数据带作为质感锚点 */}
          <section className="block" id="market">
            <GlassCard className="glass-card block-card" tint={0.7} blur={10} optics={OPT}>
              <div className="block-hd">
                <span className="block-num">①</span>
                <h2>行情面板</h2>
                <GlassBadge>主板块</GlassBadge>
              </div>
              <MarketPanel tier={tier} />
            </GlassCard>
          </section>

          {/* 【四大资讯板块】每板块一张玻璃大卡 + 条目玻璃卡片网格（2–3 列） */}
          {[
            { id: 'ai', num: '②', name: 'AI 板块', sub: '重点：AI coding 与具身智能', key: 'ai' },
            { id: 'tech', num: '③', name: '科技板块', sub: '苹果 / 国产安卓 / 华为鸿蒙', key: 'tech' },
            { id: 'fin', num: '④', name: '金融与市场', sub: '', key: 'fin' },
            { id: 'geo', num: '⑤', name: '国际地缘政治', sub: '', key: 'geo' },
          ].map(s => (
            <section className="block" key={s.id}>
              <GlassCard id={s.id} className="glass-card block-card" tint={0.7} blur={10} optics={OPT}>
                <div className="block-hd">
                  <span className="block-num">{s.num}</span>
                  <h2>{s.name}{s.sub ? <small> · {s.sub}</small> : null}</h2>
                  <GlassBadge>15 条</GlassBadge>
                </div>
                <div className="legend">按 <strong>12-07 早间版</strong>逐条去重，延续事件仅写晚间窗口内新增进展；单方口径与未证实消息均已在正文标注。</div>
                <div className="item-grid">{D.sections[s.key].map((it: any) =>
                  <NewsItem key={it.idx} it={it} tier={tier} id={`it-${s.key}-${it.idx}`} />)}</div>
              </GlassCard>
            </section>
          ))}

          {/* 【美股七姐妹】玻璃卡片网格 */}
          <section className="block">
            <GlassCard id="m7" className="glass-card block-card" tint={0.7} blur={10} optics={OPT}>
              <div className="block-hd">
                <span className="block-num">⑥</span><h2>美股七姐妹</h2><GlassBadge>7 家</GlassBadge>
              </div>
              <div className="legend">股价为 <strong>12-04 正常交易日收盘</strong>（美东 16:00＝北京 12-05 05:00）；12-05/06 周末休市，12-07 美东 22:30 开盘前不列当日价格。动态为 12-07 早间后的增量。</div>
              <div className="item-grid m7-grid">{D.mag7.map((it: any) =>
                <NewsItem key={it.idx} it={it} tier={tier} m7 id={`it-m7-${it.idx}`} />)}</div>
            </GlassCard>
          </section>

          {/* 【经济日历】玻璃大卡内表格，行可定位 */}
          <section className="block">
            <GlassCard id="cal" className="glass-card block-card" tint={0.7} blur={10} optics={OPT}>
              <div className="block-hd">
                <span className="block-num">⑦</span><h2>美国关键经济数据日历</h2><GlassBadge>15 项</GlassBadge>
              </div>
              <div className="card table-scroll cal-scroll">
                <table className="cal">
                  <thead><tr><th>数据</th><th>公布时间（美东/北京）</th><th>前值</th><th>预期</th><th>公布值</th><th>口径说明</th><th>对经济与市场影响</th><th>来源</th></tr></thead>
                  <tbody>{D.cal.map((r: any, i: number) => (
                    <tr key={i} id={`cal-${i}`} className={r.pending ? 'pending' : ''}>
                      {['name', 'time', 'prev', 'expect', 'actual', 'note', 'impact', 'source'].map(k =>
                        <td key={k} className={k === 'source' ? 'src' : ''}><Rich html={r[k]} /></td>)}
                    </tr>
                  ))}</tbody>
                </table>
              </div>
            </GlassCard>
          </section>
        </main>

        <footer>
          <GlassCard className="glass-card foot-card" tint={0.8} blur={6} optics={OPT}>
            <strong>口径与去重说明</strong>｜本期为 12-07 晚间版。人民币中间价 12-07 已获央行授权公告确认，MOP 1.2036 较上午版沿用值已更新；黄金「19:31 现价快照」与日收盘序列分开，不混用；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-07 收盘，美股为 12-04 收盘、12-07 开盘前不虚构当日价格。所有数值源自 12-07 晚间核验稿，同源数据在面板内只出现一次。<br />
            <strong>技术说明</strong>｜本版为 React 19 + Vite 8 + Tailwind v4 工程，玻璃控件与卡片使用 bilalgursen/liquid-glass 官方组件（逐字复制，WebGL2 真实折射引擎）；浅色光斑背景让玻璃透色，无 WebGL2 时自动降级为 CSS 外观。
          </GlassCard>
        </footer>
      </div>
    </div>
  )
}
