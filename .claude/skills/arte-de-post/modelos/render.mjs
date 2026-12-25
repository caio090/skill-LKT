// Renderiza modelos HTML em PNG 1080x1350.
// Uso: node render.mjs <arquivo.html> [...]   (saída em ./saida/)
// Precisa de playwright-core (ou playwright) e do Google Chrome instalado.
// CHROME_PATH sobrescreve o caminho do navegador.
import path from "node:path";
import fs from "node:fs";
let chromium;
try { ({ chromium } = await import("playwright-core")); } catch { ({ chromium } = await import("playwright")); }
const exe = process.env.CHROME_PATH || [
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/usr/bin/google-chrome",
].find((p) => fs.existsSync(p));
const dir = process.cwd();
fs.mkdirSync(path.join(dir, "saida"), { recursive: true });
const b = await chromium.launch(exe ? { executablePath: exe } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (const f of process.argv.slice(2)) {
  await p.goto("file://" + path.resolve(dir, f), { waitUntil: "networkidle" });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const out = path.join(dir, "saida", path.basename(f).replace(/\.html$/, ".png"));
  await p.screenshot({ path: out });
  console.log("ok", out);
}
await b.close();
