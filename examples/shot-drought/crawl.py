"""Crawl NHL play-by-play 2009-10 onward (regular season + playoffs) into compact extracts.
One JSON per game in extracts2/<gid>.json; skips games already extracted. Polite: 4 threads, small sleep.
Usage: python3 crawl.py [first_season_start_year]   e.g. python3 crawl.py 2009"""
import json, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extracts2')
os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0'}

def secs(p, t):
    m, s = t.split(':'); return (p - 1) * 1200 + int(m) * 60 + int(s)

def fetch(gid):
    path = os.path.join(OUT, f'{gid}.json')
    if os.path.exists(path):
        return 'have'
    url = f'https://api-web.nhle.com/v1/gamecenter/{gid}/play-by-play'
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404: return 'miss'
            time.sleep(2 + attempt * 3)
        except Exception:
            time.sleep(2 + attempt * 3)
    else:
        return 'err'
    time.sleep(0.15)
    if d.get('gameState') not in ('OFF', 'FINAL'):
        return 'notfinal'
    home, away = d['homeTeam'], d['awayTeam']
    ev = []
    for e in d.get('plays', []):
        k = e.get('typeDescKey')
        if k not in ('shot-on-goal', 'goal'): continue
        det = e.get('details', {})
        p = e['periodDescriptor']['number']
        ev.append([k[0], secs(p, e['timeInPeriod']), p, det.get('eventOwnerTeamId'),
                   det.get('zoneCode'), e.get('situationCode')])
    allt = sorted([secs(e['periodDescriptor']['number'], e['timeInPeriod']) for e in d.get('plays', []) if e['periodDescriptor']['number'] <= 3])
    maxgap = max([b - a for a, b in zip(allt, allt[1:])] + [0])
    rec = {'gid': gid, 'nplays': len(d.get('plays', [])), 'maxPlayGap': maxgap,
           'sogOfficial': [home.get('sog'), away.get('sog')], 'date': d.get('gameDate'), 'type': d.get('gameType'),
           'home': [home['id'], home['abbrev'], home.get('score')],
           'away': [away['id'], away['abbrev'], away.get('score')],
           'last': (d.get('gameOutcome') or {}).get('lastPeriodType'),
           'ev': ev}
    with open(path, 'w') as f: json.dump(rec, f)
    return 'ok'

def season_regular(y):
    n, misses = 1, 0
    while misses < 20:
        batch = [f'{y}02{i:04d}' for i in range(n, n + 40)]
        with ThreadPoolExecutor(4) as ex:
            res = list(ex.map(fetch, batch))
        for r in res:
            misses = misses + 1 if r == 'miss' else 0
        n += 40
    print(y, 'regular done up to', n, flush=True)

def season_playoffs(y):
    ids = [f'{y}030{r}{s}{g}' for r in range(1, 5) for s in range(1, 9 if r == 1 else 5 if r == 2 else 3 if r == 3 else 2)
           for g in range(1, 8)]
    # round 1 has 8 series, r2 4, r3 2, r4 1; series numbering in the id is continuous per round
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(fetch, ids))
    print(y, 'playoffs', sum(r in ('ok', 'have') for r in res), flush=True)

if __name__ == '__main__':
    for y in range(int(sys.argv[1]) if len(sys.argv) > 1 else 2009, 2027):
        season_regular(y)
        if y < 2026: season_playoffs(y)
    print('ALL DONE', flush=True)
