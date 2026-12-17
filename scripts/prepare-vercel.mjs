import { readFile, writeFile } from 'node:fs/promises';

const source = await readFile(new URL('../index.ts', import.meta.url), 'utf8');
const vercelEntrypoint = source.replace("from './server/index.js'", "from '../server/index.js'");
if (vercelEntrypoint === source) {
  throw new Error('Expected server app import was not found in index.ts');
}
await writeFile(new URL('../public/index.ts', import.meta.url), vercelEntrypoint);
console.log('Prepared Express entrypoint at public/index.ts for Vercel.');
