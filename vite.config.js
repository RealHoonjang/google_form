import { defineConfig } from 'vite'

export default defineConfig({
  server: {
    host: '0.0.0.0', // 모든 네트워크 인터페이스에서 접근 가능
    port: 5173,
    open: true, // 자동으로 브라우저 열기
    strictPort: false, // 포트가 사용 중이면 다른 포트 사용
  }
})

