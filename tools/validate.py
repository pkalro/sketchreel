"""Check a .sketch script against the Sketchreel app and render each scene's final frame.

Usage:
    python3 tools/validate.py path/to/video.sketch [--time] [--out frames/] [scene numbers...]

Prints the app's problem count, timing per scene, text overlaps, text near the board edge and small text,
then writes frames/sNN.png (final frame of each scene) and frames/sheet.png (contact sheet).
Needs: pip install playwright pillow && playwright install chromium
"""
import sys, json, re, os, pathlib
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
SK = next((a for a in args if a.endswith('.sketch')), None)
if not SK: sys.exit(__doc__)
OUT = args[args.index('--out')+1] if '--out' in args else 'frames/'
OUT = OUT.rstrip('/') + '/'
os.makedirs(OUT, exist_ok=True)
APP = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
only = {int(a) for a in args if a.isdigit()}
src = open(SK, encoding='utf-8').read()

# caret positions: just after each `scene` line
offs, pos = [], 0
for line in src.split('\n'):
    if line.startswith('scene '):
        offs.append(pos + len(line))
    pos += len(line) + 1

MEASURE = r"""()=>{
 const out=[];
 for(const d of document.querySelectorAll('#vp div.t')){
  const op=parseFloat(getComputedStyle(d).opacity); if(op<0.05||!d.isConnected||!d.textContent.trim()) continue;
  const l=parseFloat(d.style.left),t=parseFloat(d.style.top),w=d.offsetWidth,h=d.offsetHeight;
  out.push({s:d.textContent.slice(0,40),l,t,r:l+w,b:t+h,fs:parseFloat(d.style.fontSize)});
 }
 return out;}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1600, 'height': 1000})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(APP); pg.wait_for_timeout(800)
    pg.evaluate("s=>{const t=document.querySelector('#src');t.value=s;t.dispatchEvent(new Event('input'))}", src)
    pg.wait_for_timeout(1200)
    print('probBtn:', pg.inner_text('#probBtn'))
    print('meta   :', pg.inner_text('#meta'))
    segs = pg.eval_on_selector_all('.tseg', 'ns=>ns.map(n=>n.getAttribute("title"))')
    for s in segs: print('  ', s)
    if '--time' in sys.argv: b.close(); sys.exit()
    for i, o in enumerate(offs, 1):
        if only and i not in only: continue
        pg.evaluate("o=>{const t=document.querySelector('#src');t.focus();t.setSelectionRange(o,o);t.dispatchEvent(new Event('keyup'))}", o)
        pg.wait_for_timeout(2600)
        pg.locator('#vp').screenshot(path=f'{OUT}s{i:02d}.png')
        m = pg.evaluate(MEASURE)
        warn = []
        for e in m:
            if e['fs'] < 56: warn.append(f"small {e['fs']}px: {e['s']}")
            if e['l'] < 40 or e['t'] < 20 or e['r'] > 1880 or e['b'] > 1060: warn.append(f"edge {round(e['l'])},{round(e['t'])},{round(e['r'])},{round(e['b'])}: {e['s']}")
        for a in range(len(m)):
            for c in range(a + 1, len(m)):
                A, C = m[a], m[c]
                ix = min(A['r'], C['r']) - max(A['l'], C['l']); iy = min(A['b'], C['b']) - max(A['t'], C['t'])
                # text boxes include line-height padding; flag only real overlap
                if ix > 8 and iy > 0.35 * min(A['b'] - A['t'], C['b'] - C['t']):
                    warn.append(f"overlap: '{A['s']}' / '{C['s']}'")
        print(f's{i:02d}', 'OK' if not warn else '\n   ' + '\n   '.join(warn))
    if errs: print('PAGE ERRORS:', errs)
    b.close()

# contact sheet of all rendered scene frames
try:
    from PIL import Image
    import glob
    fs = sorted(glob.glob(OUT + 's[0-9][0-9].png'))
    if fs:
        tw, th, cols = 480, 270, 4
        rows = (len(fs) + cols - 1) // cols
        sh = Image.new('RGB', (cols * tw, rows * th), '#000')
        for k, f in enumerate(fs):
            sh.paste(Image.open(f).convert('RGB').resize((tw, th)), ((k % cols) * tw, (k // cols) * th))
        sh.save(OUT + 'sheet.png'); print('sheet:', OUT + 'sheet.png')
except Exception as e:
    print('sheet failed', e)
