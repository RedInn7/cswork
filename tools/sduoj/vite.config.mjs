import vue from '@vitejs/plugin-vue2';
import { defineConfig } from 'vite';
export default defineConfig({
  plugins: [vue()],
  base: '/sduoj-assets/',
  build: {
    outDir: '../../public/sduoj-assets',
    emptyOutDir: true,
    cssCodeSplit: false,
    rollupOptions: {
      input: 'src/main.js',
      output: { entryFileNames: 'app.js', assetFileNames: '[name][extname]' },
    },
  },
});
