import { readFile, writeFile } from 'node:fs/promises';

const html = await readFile(new URL('../public/index.html', import.meta.url), 'utf8');
await writeFile(
  new URL('../server/generated-index.ts', import.meta.url),
  `export const spaHtml = ${JSON.stringify(html)};\n`,
);
console.log('Generated the SPA HTML module used by the root Express route.');
