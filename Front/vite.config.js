// Front/vite.config.js
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    host: '0.0.0.0',      // слушать все интерфейсы (важно для Docker)
    port: 3000,
    strictPort: true,
    hmr: {
      clientPort: 3000,   // для корректной работы HMR через порт 3000
      protocol: 'ws',
      port: 24678         // WebSocket порт для HMR
    },
    proxy: {
      '/api': {
        target: 'http://backend:8000',  // имя сервиса в docker-compose
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
  define: {
    'import.meta.env.VITE_API_BASE_URL': JSON.stringify('http://localhost:8000/api'),
  }
})