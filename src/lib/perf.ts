/* 【性能自适应】低 / 中 / 高三档：依据硬件信号 + 实测帧率自动选档，用户可手动覆盖。
   这里只做检测与决策，不改任何官方玻璃组件；可调整阈值或每档的玻璃数量。 */

export type Tier = 'high' | 'mid' | 'low'

/** 采样帧率：50 帧求平均，返回 fps。低配机器首屏会明显掉帧。 */
export function sampleFps(frames = 50): Promise<number> {
  return new Promise(resolve => {
    let n = 0, last = performance.now()
    const tick = (now: number) => {
      n += 1
      if (n >= frames) resolve(Math.round((frames * 1000) / (now - last)))
      else requestAnimationFrame(tick)
    }
    requestAnimationFrame(tick)
  })
}

/** WebGL2 是否可用：不可用则 official 组件自身降级 CSS，档位可直接判定 low。 */
export function hasWebGL2(): boolean {
  try {
    const c = document.createElement('canvas')
    return !!(c.getContext('webgl2'))
  } catch { return false }
}

/** 硬件粗判：逻辑核心数与内存是低配机最稳定的信号。 */
export function hardwareHint(): 'low' | 'mid' | 'high' {
  const cores = (navigator as any).hardwareConcurrency || 4
  const mem = (navigator as any).deviceMemory || 4
  if (cores <= 4 || mem <= 4) return 'low'
  if (cores <= 8 || mem <= 8) return 'mid'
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
 *  优化依据（liquidglass.onemorethink.dev/docs + 官方 engine.ts 成本模型）：
 *  引擎单 WebGL2 context 画全页、离屏不画、静止停 RAF、局部重绘、背景按 1/4 分辨率采样；
 *  这些随官方组件逐字复制天然生效。我们侧唯一持续「脏源」是 CSS 光斑动画——它每帧改变
 *  玻璃背后的背景，逼引擎反复重拍/上传纹理。故降档只降光斑与条目卡，不牺牲首屏折射。 */
export const TIER_CONFIG: Record<Tier, {
  label: string; desc: string; glassItems: boolean; orbs: number; orbMotion: boolean
}> = {
  high: { label: '高 · 全玻璃', desc: '全部官方 WebGL2 玻璃，光斑流动', glassItems: true, orbs: 5, orbMotion: true },
  mid: { label: '中 · 均衡', desc: '保留大卡与控件折射，条目卡换 CSS 毛玻璃', glassItems: false, orbs: 4, orbMotion: true },
  low: { label: '低 · 流畅', desc: '条目卡纯半透、光斑静止，保留首屏与大卡折射', glassItems: false, orbs: 3, orbMotion: false },
}
