import { readFile, writeFile } from 'node:fs/promises';

const html = await readFile(new URL('../public/index.html', import.meta.url), 'utf8');
await writeFile(
  new URL('../server/generated-index.js', import.meta.url),
  `export const spaHtml = ${JSON.stringify(html)};\n`,
);
console.log('Generated server HTML module for the Vercel Express root route.');
