import tailwindcss from '@tailwindcss/vite'
import viteReact from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
import { fileURLToPath, URL } from 'node:url'

export default defineConfig({
  base: './',
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
  plugins: [tailwindcss(), viteReact()],
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    /* 【构建引擎·分包与缓存策略】把稳定的 React 与官方液体玻璃引擎从每期变动的日报代码中拆出：
       换期只改 data.json / App.tsx 时，react-vendor 与 glass-engine 的哈希不变，浏览器与 CDN 直接复用缓存。
       可改：分组边界（如把 cn 归入 react-vendor）；官方 40 文件与 @ui-sdk/* 必须同组，避免跨 chunk 循环初始化。 */
    rollupOptions: {
      output: {
        manualChunks(id: string) {
          if (/[\\/]node_modules[\\/](react|react-dom|scheduler)[\\/]/.test(id)) return 'react-vendor'
          if (/[\\/]node_modules[\\/]@ui-sdk[\\/]/.test(id) || /[\\/]src[\\/]components[\\/]liquid-glass[\\/]/.test(id)) return 'glass-engine'
          if (/[\\/]src[\\/]data\.json$/.test(id)) return 'report-data'
          return undefined
        },
      },
    },
  },
})
