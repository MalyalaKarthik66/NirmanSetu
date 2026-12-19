import { resolve } from 'path';
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  cacheDir: 'node_modules/.vite-lab',
  build: {
    outDir: 'dist-lab',
    rollupOptions: {
      input: resolve(__dirname, 'lab.html'),
    },
  },
  plugins: [
    react(),
    {
      name: 'serve-regulatory-lab-html',
      configureServer(server) {
        server.middlewares.use((req, _res, next) => {
          if (req.url === '/' || req.url === '/index.html' || req.url?.startsWith('/?')) {
            req.url = '/lab.html';
          }
          next();
        });
      },
    },
  ],
  server: {
    host: '0.0.0.0',
    port: 5174,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
      },
    },
  },
});
