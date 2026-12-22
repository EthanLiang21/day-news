/* 【性能自适应】低 / 中 / 高三档：依据硬件信号 + 实测帧率自动选档，用户可手动覆盖。
   这里只做检测与决策，不改任何官方玻璃组件；可调整阈值或每档的玻璃数量。 */

export type Tier = 'high' | 'mid' | 'low'

/** 采样帧率：50 帧求平均，返回 fps。低配机器首屏会明显掉帧。
 *  【引擎加固·可改阈值】timeoutMs 为超时兜底（默认 1200ms）：后台标签页或 rAF 被节流/暂停时
 *  旧实现 Promise 永不 settle，自动档会一直卡在最重的 high；现在超时按保守 20fps 触发降档。
 *  可改：frames 采样帧数、timeoutMs 超时时长；不改动返回类型与 decideTier 的档位语义。 */
export function sampleFps(frames = 50, timeoutMs = 1200): Promise<number> {
  return new Promise(resolve => {
    if (typeof document !== 'undefined' && document.hidden) { resolve(0); return }
    let n = 0, raf = 0, settled = false
    const last = performance.now()
    const finish = (fps: number) => {
      if (settled) return
      settled = true
      cancelAnimationFrame(raf)
      clearTimeout(timer)
      resolve(fps)
    }
    const tick = (now: number) => {
      n += 1
      if (n >= frames) finish(Math.round((frames * 1000) / Math.max(1, now - last)))
      else raf = requestAnimationFrame(tick)
    }
    // 超时兜底：返回 20fps 让 decideTier 自动降一档，避免卡在 high 拖慢弱机
    const timer = setTimeout(() => finish(20), timeoutMs)
    raf = requestAnimationFrame(tick)
  })
}

/** WebGL2 是否可用：不可用则官方组件自身降级 CSS，档位可直接判定 low。
 *  【引擎加固】探测用的 context 必须主动释放：浏览器对同时存活的 WebGL context 有上限，
 *  不释放会白占一个名额，弱机/移动端可能挤掉官方玻璃引擎的真实 context。 */
export function hasWebGL2(): boolean {
  try {
    const c = document.createElement('canvas')
    const gl = c.getContext('webgl2')
    if (!gl) return false
    gl.getExtension('WEBGL_lose_context')?.loseContext()
    c.width = 0
    c.height = 0
    return true
  } catch { return false }
}

/** 硬件粗判：逻辑核心数与内存是低配机最稳定的信号。
 *  【引擎加固·可改阈值】deviceMemory 在 Safari/Firefox 为 undefined，旧实现默认 4GB
 *  会把高核心数机器一律误判为 low；现在仅在内存值真实存在时参与判定。 */
export function hardwareHint(): 'low' | 'mid' | 'high' {
  const cores = (navigator as any).hardwareConcurrency
  const mem = (navigator as any).deviceMemory
  const c = typeof cores === 'number' && cores > 0 ? cores : 4
  if (typeof mem === 'number' && mem > 0 && mem <= 4) return 'low'
  if (c <= 4) return 'low'
  if (c <= 8 || (typeof mem === 'number' && mem > 0 && mem <= 8)) return 'mid'
  return 'high'
}

/** 综合决策：先取硬件保守档，再按实测帧率降一档（不升档，避免抖动）。 */
export function decideTier(hint: 'low' | 'mid' | 'high', fps: number, webgl2: boolean): Tier {
  if (!webgl2) return 'low'
  let t: Tier = hint
  if (fps < 24) t = t === 'high' ? 'mid' : 'low'
  else if (fps < 40 && t === 'high') t = 'mid'
  return t
}

/** 每档的玻璃策略。
 *  性能重做后：长内容区（板块/条目/图表/矩阵/页脚）统一用 CSS 玻璃，零 WebGL、滚动不重采样；
 *  真实 WebGL 折射只保留首屏 hero/顶栏/控制栏/报价卡（约 20 个 host，固定在视口或首屏）。
 *  三档现在只调光斑数量/动画与 CSS 模糊，画面质感几乎一致，差异在流动感与合成开销。
 *  优化依据：liquidglass.onemorethink.dev/docs + 官方 engine.ts（单 context、离屏不画、静止停 RAF、
 *  局部重绘、背景 1/4 采样）。真正的卡顿源是长页堆大量 WebGL 画布 + 持续动画光斑，已从架构消除。 */
export const TIER_CONFIG: Record<Tier, {
  label: string; desc: string; glassItems: boolean; orbs: number; orbMotion: boolean
}> = {
  high: { label: '高 · 全玻璃', desc: '真实折射首屏 + 光斑流动', glassItems: true, orbs: 5, orbMotion: true },
  mid: { label: '中 · 均衡', desc: '真实折射首屏 + 光斑放慢', glassItems: false, orbs: 4, orbMotion: true },
  low: { label: '低 · 流畅', desc: '真实折射首屏 + 光斑静止', glassItems: false, orbs: 3, orbMotion: false },
}
