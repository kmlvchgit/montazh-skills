"""Выгружает звуки earshot (domain=motion) в папку-библиотеку для скилла real-sfx.
Запуск: python3 tools/earshot_library.py [папка]   (по умолчанию work/sfx-library/earshot)"""
import sys, os, wave, json, subprocess
import numpy as np
from earshot import sounds as catalogue
out = sys.argv[1] if len(sys.argv) > 1 else 'work/sfx-library/earshot'
cat = json.loads(subprocess.run([sys.executable, '-m', 'earshot', 'sounds', '--domain', 'motion', '--json'], capture_output=True, text=True).stdout)
ok = 0
for s in cat['sounds']:
    sid = s['id'] if isinstance(s, dict) else s
    fam = sid.split('/')[0]
    path = os.path.join(out, fam, sid.replace('/', '_') + '.wav')
    if os.path.exists(path): ok += 1; continue
    try:
        y, meta = catalogue.render(sid, seed=1)
    except Exception as e:
        print('skip', sid, e); continue
    y = np.asarray(y, dtype=np.float64)
    if y.ndim == 1: y = np.stack([y, y], 1)
    if y.shape[0] == 2 and y.shape[1] != 2: y = y.T
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    ok += 1
print('готово:', ok, 'звуков в', out)
