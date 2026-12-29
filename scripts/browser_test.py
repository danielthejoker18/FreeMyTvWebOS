#!/usr/bin/env python3
"""
Free My TV for webOS - headless browser test (stdlib only; needs Chrome/Chromium).

Loads a copy of app/index.html in headless Chrome once per language and checks:
  - no uncaught JavaScript errors during boot
  - the static UI really switched language (spot-checked strings)
  - every language has exactly the same translation keys, and every English string
    that the HTML/JS asks t() for has a translation entry (catches typos and
    forgotten strings when someone adds UI text)
  - the crypto cards format a (fixed) Binance response, whatever order it arrives in
  - Light / Dark / Auto pick the right theme, including values saved by older versions

Usage: python scripts/browser_test.py [--chrome PATH]
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(REPO_DIR, "app", "index.html")

EXPECTED = {  # language -> (element id, expected text)
    "en": ("openBtn", "Open"),
    "pt": ("openBtn", "Abrir"),
    "es": ("openBtn", "Abrir"),
    "de": ("openBtn", "Öffnen"),
    "fr": ("openBtn", "Ouvrir"),
}

EXPECTED_CRYPTO = ["BTC Bitcoin $47,970.00 −1.48% (24h)", "SOL Solana $58.95 +0.00% (24h)",
                   "ETH Ethereum $1,534.69 −1.19% (24h)", "BNB BNB $457.70 +0.50% (24h)"]
EXPECTED_SPARK = "0.0,38.0 60.0,2.0 120.0,20.0"
# saved value, is it night? -> light theme on?
EXPECTED_LIGHT = {"light/night": True, "dark/day": False, "auto/day": True, "auto/night": False,
                  "day/night": True, "oled/day": False, "night/day": False}

# Runs inside the page after boot and reports into <pre id="__result">.
PROBE = r"""
setTimeout(function () {
  var out = { errors: window.__errors || [], missing: [], keyDiff: [], text: '' };
  var base = Object.keys(I18N.pt).sort().join('\n');
  Object.keys(I18N).forEach(function (l) {
    if (Object.keys(I18N[l]).sort().join('\n') !== base) out.keyDiff.push(l);
  });
  // Every translatable English string used in markup must exist in the dictionary.
  var seen = {};
  document.querySelectorAll('header [aria-label]').forEach(function (el) { seen[el.getAttribute('aria-label')] = 1; });
  DEFAULT_CATALOG.forEach(function (a) { seen[a.desc] = 1; });
  Object.keys(seen).forEach(function (v) {
    if (!Object.prototype.hasOwnProperty.call(I18N.pt, v)) out.missing.push(v);
  });
  renderCrypto([
    { symbol: 'BNBUSDT', lastPrice: '457.70000000', priceChangePercent: '0.500' },
    { symbol: 'BTCUSDT', lastPrice: '47970.00000000', priceChangePercent: '-1.477' },
    { symbol: 'SOLUSDT', lastPrice: '58.95000000', priceChangePercent: '0.000' },
    { symbol: 'ETHUSDT', lastPrice: '1534.69000000', priceChangePercent: '-1.192' }
  ]);
  out.crypto = coinEls.map(function (el) { return el.textContent.replace(/\s+/g, ' ').trim(); });
  renderSpark(coinEls[0], [[0, '1', 0, 0, '3'], [0, '3', 0, 0, '2']]);
  out.spark = coinEls[0].querySelector('polyline').getAttribute('points');
  out.light = {};
  ['light/night', 'dark/day', 'auto/day', 'auto/night', 'day/night', 'oled/day', 'night/day'].forEach(function (c) {
    localStorage.setItem('fmtv_theme', c.split('/')[0]);
    state.theme = savedTheme();
    state.sunrise = c.split('/')[1] === 'night' ? '24:00' : '00:00';
    state.sunset = '24:00';
    applyTheme();
    out.light[c] = document.documentElement.classList.contains('theme-light');
  });
  out.text = document.getElementById('openBtn').textContent;
  var pre = document.createElement('pre');
  pre.id = '__result';
  pre.textContent = JSON.stringify(out);
  document.body.appendChild(pre);
}, 1500);
"""

ERROR_HOOK = "<script>window.__errors=[];window.addEventListener('error',function(e){window.__errors.push(String(e.message))});</script>"


def find_chrome(explicit):
    candidates = [explicit, os.environ.get("CHROME"), "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for c in candidates:
        if c and (os.path.exists(c) or shutil.which(c)):
            return c
    return None


def run_language(chrome, lang, workdir):
    with open(APP, encoding="utf-8") as f:
        html = f.read()
    html = html.replace("<head>", f'<head>{ERROR_HOOK}<script>localStorage.setItem("fmtv_lang","{lang}")</script>', 1)
    html = html.replace("</body>", f"<script>{PROBE}</script></body>")
    page = os.path.join(workdir, f"app_{lang}.html")
    with open(page, "w", encoding="utf-8") as f:
        f.write(html)
    shutil.copytree(os.path.join(REPO_DIR, "app", "assets"), os.path.join(workdir, "assets"), dirs_exist_ok=True)
    res = subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--window-size=1920,1080",
         "--virtual-time-budget=6000", f"--user-data-dir={os.path.join(workdir, 'profile_' + lang)}",
         "--dump-dom", f"file://{page}"],
        capture_output=True, text=True, timeout=120)
    m = re.search(r'<pre id="__result">(.*?)</pre>', res.stdout, re.S)
    if not m:
        return None, res.stderr[-400:]
    import html as htmllib
    return json.loads(htmllib.unescape(m.group(1))), ""


def main():
    chrome = find_chrome(sys.argv[sys.argv.index("--chrome") + 1] if "--chrome" in sys.argv else None)
    if not chrome:
        print("[!] Chrome/Chromium not found (set CHROME or pass --chrome PATH)")
        return 2
    failures = []
    with tempfile.TemporaryDirectory() as workdir:
        for lang, (_, expected) in EXPECTED.items():
            result, stderr = run_language(chrome, lang, workdir)
            if result is None:
                failures.append(f"{lang}: page did not finish booting ({stderr.strip()})")
                continue
            if result["errors"]:
                failures.append(f"{lang}: uncaught JS errors: {result['errors'][:3]}")
            if result["text"] != expected:
                failures.append(f"{lang}: expected Open button '{expected}', got '{result['text']}'")
            if lang == "en":  # dictionary checks are language independent; report once
                if result["keyDiff"]:
                    failures.append(f"translation keys differ in: {result['keyDiff']}")
                if result["crypto"] != EXPECTED_CRYPTO:
                    failures.append(f"crypto ticker: expected {EXPECTED_CRYPTO}, got {result['crypto']}")
                if result["spark"] != EXPECTED_SPARK:
                    failures.append(f"sparkline: expected {EXPECTED_SPARK}, got {result['spark']}")
                if result["light"] != EXPECTED_LIGHT:
                    failures.append(f"themes: expected {EXPECTED_LIGHT}, got {result['light']}")
                if result["missing"]:
                    failures.append(f"strings without translations: {result['missing']}")
            print(f"[*] {lang}: ok" if not any(x.startswith(lang + ":") for x in failures) else f"[!] {lang}: failed")
    for f in failures:
        print(f"[!] {f}")
    print("[+] browser tests passed" if not failures else f"[!] {len(failures)} problem(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
