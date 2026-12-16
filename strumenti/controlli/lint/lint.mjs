// Estrae lo script principale dell'app e lo controlla con ESLint: nessun errore e nessun avviso ammesso.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { ESLint } from "eslint";
import globals from "globals";
const qui = fileURLToPath(new URL(".", import.meta.url));
const html = readFileSync(qui + "../../../app/torre/prova/index.html", "utf8");
const m = html.match(/<script type="module">([\s\S]*?)<\/script>/);
if (!m) { console.error("Script principale non trovato"); process.exit(1); }
const eslint = new ESLint({ cwd: qui, overrideConfigFile: true, overrideConfig: [{
  languageOptions: { ecmaVersion: 2024, sourceType: "module", globals: { ...globals.browser, satellite: "readonly" } },
  rules: { "no-undef": "error", "no-unused-vars": ["error", { args: "none", caughtErrors: "none", varsIgnorePattern: "^_" }], "no-redeclare": "error",
    "no-dupe-keys": "error", "no-unreachable": "error", "no-dupe-else-if": "error", "no-self-assign": "error", "no-duplicate-case": "error",
    "no-func-assign": "error", "no-const-assign": "error", "no-unused-expressions": ["error", { allowShortCircuit: true, allowTernary: true }] } }] });
const [r] = await eslint.lintText(m[1], { filePath: qui + "app.mjs" });
for (const x of r.messages) console.log(`riga ${x.line}:${x.column}  ${x.message}  (${x.ruleId})`);
console.log(r.messages.length ? `${r.messages.length} problemi nel codice dell'app` : "Codice dell'app pulito: nessun errore, nessuna variabile inutile.");
process.exit(r.messages.length ? 1 : 0);
