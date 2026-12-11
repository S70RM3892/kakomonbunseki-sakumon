// tango.md を PDF にする。 node build-pdf.mjs
// 必要なもの: pandoc、playwright(Chromium)、フォント IPAex明朝・IPAexゴシック・Latin Modern
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const here = path.dirname(fileURLToPath(import.meta.url));
const html = execFileSync('pandoc', ['-f', 'gfm', '-t', 'html', '--wrap=none'], { input: fs.readFileSync(path.join(here, 'tango.md'), 'utf8'), encoding: 'utf8', maxBuffer: 1 << 26 });
const css = `
@page { size: A4; margin: 14mm 12mm 16mm; }
body { font-family: "Latin Modern Roman", "IPAexMincho", serif; font-size: 9.5pt; line-height: 1.55; margin: 0; }
h1, h2, h3, th, strong { font-family: "IPAexGothic", sans-serif; }
h1 { font-size: 15pt; border-bottom: 1.5px solid #000; padding-bottom: 4px; }
h2 { font-size: 12.5pt; margin-top: 1.6em; break-before: page; border-bottom: 1px solid #000; }
h2:first-of-type { break-before: auto; }
h3 { font-size: 11pt; }
table { border-collapse: collapse; width: 100%; margin: 6px 0; }
colgroup { display: none; }
th, td { border: 0.6px solid #666; padding: 3px 6px; text-align: left; vertical-align: top; }
th { background: #eee; }
td:first-child { width: 24%; }
td:last-child { width: 11%; white-space: nowrap; font-size: 8.5pt; }
tr { break-inside: avoid; }
code { font-family: inherit; }
`;
const browser = await chromium.launch();
const tab = await browser.newPage();
await tab.setContent(`<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>${css}</style></head><body>${html}</body></html>`, { waitUntil: 'load' });
await tab.pdf({ path: path.join(here, '京大英語_単語帳.pdf'), preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
await browser.close();
