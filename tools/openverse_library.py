"""Скачивает настоящие записанные звуки CC0 из Openverse (api.openverse.org) в библиотеку для real-sfx.
Только лицензия CC0 (без указания автора). Запуск: python3 tools/openverse_library.py [папка] [сколько_на_категорию]"""
import sys, os, json, time, urllib.request, urllib.parse, urllib.error
out = sys.argv[1] if len(sys.argv) > 1 else 'work/sfx-library/openverse'
per = int(sys.argv[2]) if len(sys.argv) > 2 else 15
CATS = {  # категория: (запрос, макс. длительность мс)
 'whoosh':('whoosh',6000),'swoosh':('swoosh transition',6000),'hit':('impact hit',4000),'boom':('cinematic boom',8000),
 'riser':('riser',12000),'pop':('pop',2000),'click':('mouse click',1500),'ding':('ding bell notification',4000),
 'chime':('chime',6000),'typing':('keyboard typing',10000),'shutter':('camera shutter',3000),'swipe':('swipe',3000),
 'glitch':('glitch',4000),'paper':('paper rustle',5000),'cash':('cash register',4000),'applause':('applause',15000),
 'heartbeat':('heartbeat',10000),'footsteps':('footsteps',10000),'door':('door close',5000),'wind':('wind',30000),
 'city':('city ambience',60000),'crowd':('crowd ambience',60000),'scratch':('record scratch',4000),'tick':('clock tick',8000),
}
UA = {'User-Agent': 'montazh-tools/1.0'}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: return r.read(8_000_000)
credits = []
for cat, (q, maxms) in CATS.items():
    d = os.path.join(out, cat); os.makedirs(d, exist_ok=True); n = len(os.listdir(d))
    url = 'https://api.openverse.org/v1/audio/?' + urllib.parse.urlencode({'q': q, 'license': 'cc0', 'page_size': 20})
    res = None
    for attempt in range(4):
        try: res = json.loads(get(url))['results']; break
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(min(60, int(e.headers.get('Retry-After') or 30))); continue
            print('search fail', cat, e); break
        except Exception as e: print('search fail', cat, e); break
    if res is None: continue
    for r in res:
        if n >= per: break
        dur = r.get('duration') or 0
        if not dur or dur > maxms: continue
        ext = (r.get('filetype') or 'mp3').split('/')[-1]
        path = os.path.join(d, f"{cat}_{r['id'][:8]}.{ext}")
        if not os.path.exists(path):
            try: open(path, 'wb').write(get(r['url']))
            except Exception as e: print('skip', r['url'][:60], e); continue
            time.sleep(.3)
        credits.append({'file': os.path.relpath(path, out), 'title': r['title'], 'creator': r.get('creator'), 'license': r['license'],
                        'source': r.get('foreign_landing_url'), 'duration_ms': dur})
        n += 1
    print(cat, n); time.sleep(1)
json.dump(credits, open(os.path.join(out, 'credits.json'), 'w'), ensure_ascii=False, indent=1)
print('готово:', len(credits), 'звуков в', out)
