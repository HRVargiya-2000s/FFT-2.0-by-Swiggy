import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig({
  plugins:[react()],
  server:{ proxy:{'/api':process.env.API_PROXY_TARGET||'http://localhost:3001'} },
  // Vercel serves public/ from its CDN; assets/brand is copied there on each clean build.
  publicDir:'assets',
  build:{outDir:'public',emptyOutDir:true}
});
