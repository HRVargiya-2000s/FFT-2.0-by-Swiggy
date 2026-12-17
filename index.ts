// Root Express entrypoint for Vercel. Vite's static files are served from public/.
import express from 'express';
import api from './server/index.js';

const app=express();
// Serve Vite's production assets locally; Vercel also publishes `public/`
// through its static asset CDN for production deployments.
app.use(express.static('public'));
app.use(api);
export default app;
