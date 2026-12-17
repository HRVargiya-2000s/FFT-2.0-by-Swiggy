// Root Express entrypoint for Vercel. Vite's static files are served from public/.
import express from 'express';
import api from './server/index.js';
import { spaHtml } from './server/generated-index.js';

const app=express();
app.get('/', (_request, response) => response.type('html').send(spaHtml));
app.use(api);
export default app;
