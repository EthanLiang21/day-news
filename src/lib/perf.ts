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
