// Root Express entrypoint for Vercel. Vite's static files are served from public/.
import express from 'express';
import api from './server/index.js';

const app=express();
app.use(api);
export default app;
