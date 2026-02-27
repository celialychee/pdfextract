// import { defineConfig } from "vite";
// import react from "@vitejs/plugin-react";

// export default defineConfig({
//   plugins: [react()],
//   server: {
//     host: true, // 允许外部访问
//     port: 5173,
//     // allowedHosts: "all", // ⭐ 关键：允许该域名访问
//     allowedHosts: [
//         "a-aide-20260209-60bf480-50103603.intern-ai.org.cn"
//       ],
//   },
// });S
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "path"

export default defineConfig({
  base: "./", // ⭐ 关键：适配 /proxy/ 子路径部署
  // root: './',
  // base: '/proxy/5173',
  plugins: [react()],
  server: {
    host: "0.0.0.0",
    port: 5173,
    allowedHosts: [
      // "a-aide-20260209-60bf480-50103603.intern-ai.org.cn"
      '.intern-ai.org.cn'
    ],
    hmr: {
      clientPort: 443  // 关键：让 HMR 走 https 代理端口
    }
  },
  optimizeDeps: {
    force: true        // 强制重新生成 .vite/deps
  },
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "src"),
    },
  },
});