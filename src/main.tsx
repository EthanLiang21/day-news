import { Component, StrictMode, type ErrorInfo, type ReactNode } from 'react'
import { createRoot } from 'react-dom/client'
import './styles.css'
import './report.css'
import App from './App'

/* 【错误边界·换期兜底】日报数据每期由脚本生成，若某期字段缺失或类型异常，
   旧实现会整页白屏；这里把渲染异常收敛为可读的降级卡片并提供重载入口。
   可改：下面的提示文案与按钮文字；勿删 componentDidCatch 的日志（排障依据）。 */
class ErrorBoundary extends Component<{ children: ReactNode }, { error: Error | null }> {
  state: { error: Error | null } = { error: null }
  static getDerivedStateFromError(error: Error) {
    return { error }
  }
  componentDidCatch(error: Error, info: ErrorInfo) {
    console.error('[DayNews] 页面渲染异常：', error, info.componentStack)
  }
  render() {
    if (!this.state.error) return this.props.children
    return (
      <div className="wrap" style={{ padding: '48px 20px' }}>
        <div className="glass-card css-panel foot-card" role="alert">
          <h2 style={{ margin: '0 0 10px', fontSize: 20 }}>本期内容暂时无法显示</h2>
          <p style={{ margin: '0 0 16px', color: '#475569' }}>
            数据字段可能尚未就绪或存在格式异常，请刷新重试；若持续出现，请切换回上一期版本。
          </p>
          <button type="button" className="copy-btn" style={{ padding: '8px 16px', borderRadius: 999 }}
            onClick={() => window.location.reload()}>重新加载</button>
        </div>
      </div>
    )
  }
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <ErrorBoundary><App /></ErrorBoundary>
  </StrictMode>,
)
