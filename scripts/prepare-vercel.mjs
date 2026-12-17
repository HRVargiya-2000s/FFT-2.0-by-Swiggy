import { readFile, writeFile } from 'node:fs/promises';

let html = await readFile(new URL('../public/index.html', import.meta.url), 'utf8');
const scriptMatch = html.match(/<script[^>]+src="([^"]+)"[^>]*><\/script>/i);
const styleMatch = html.match(/<link[^>]+href="([^"]+\.css)"[^>]*>/i);
if (!scriptMatch || !styleMatch) throw new Error('Vite output is missing its JavaScript or CSS asset.');

const [script, style] = await Promise.all([
  readFile(new URL(`../public${scriptMatch[1]}`, import.meta.url), 'utf8'),
  readFile(new URL(`../public${styleMatch[1]}`, import.meta.url), 'utf8'),
]);
const inlineScript = script.replace(/<\/script/gi, '<\\/script');
const inlineStyle = style.replace(/<\/style/gi, '<\\/style');
html = html.replace(scriptMatch[0], `<script type="module">${inlineScript}</script>`);
html = html.replace(styleMatch[0], `<style>${inlineStyle}</style>`);

for (const [file, mime] of [
  ['food-for-thought-challenge.png', 'image/png'],
  ['swiggy-diaries.png', 'image/png'],
]) {
  const bytes = await readFile(new URL(`../assets/brand/${file}`, import.meta.url));
  const dataUri = `data:${mime};base64,${bytes.toString('base64')}`;
  html = html.replaceAll(`/brand/${file}`, dataUri);
}

const source = await readFile(new URL('../index.ts', import.meta.url), 'utf8');
let entrypoint = source.replace("from './server/index.js'", "from '../server/index.js'");
if (entrypoint === source || !entrypoint.includes('app.use(api);')) {
  throw new Error('Could not prepare the Express entrypoint for the Vercel output directory.');
}
entrypoint = entrypoint.replace(
  'app.use(api);',
  `app.get('/', (_request, response) => response.type('html').send(${JSON.stringify(html)}));\napp.use(api);`,
);
await writeFile(new URL('../public/index.ts', import.meta.url), entrypoint);
console.log('Prepared public/index.ts with the Express API and a self-contained frontend page.');
