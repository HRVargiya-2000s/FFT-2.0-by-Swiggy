import { readFile, writeFile } from 'node:fs/promises';

const [source, html] = await Promise.all([
  readFile(new URL('../index.ts', import.meta.url), 'utf8'),
  readFile(new URL('../public/index.html', import.meta.url), 'utf8'),
]);
let vercelEntrypoint = source.replace("from './server/index.js'", "from '../server/index.js'");
if (vercelEntrypoint === source) {
  throw new Error('Expected server app import was not found in index.ts');
}
const rootRoute = `app.get('/', (_request, response) => response.type('html').send(${JSON.stringify(html)}));\napp.use(api);`;
if (!vercelEntrypoint.includes('app.use(api);')) {
  throw new Error('Expected Express app mount was not found in index.ts');
}
vercelEntrypoint = vercelEntrypoint.replace('app.use(api);', rootRoute);
await writeFile(new URL('../public/index.ts', import.meta.url), vercelEntrypoint);
console.log('Prepared Express entrypoint at public/index.ts with the built SPA root for Vercel.');
