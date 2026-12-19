"""Shot droughts vs chance, the score-state inversion, and release after a drought.
Regulation only (0..3600 s), official SOG (shot-on-goal + goal)."""
import json, glob, random, collections, bisect

REG = 3600
random.seed(7)

def mmss(s): return f'{s // 60}:{s % 60:02d}'

games = []
for p in glob.glob('extracts2/*.json'):
    g = json.load(open(p))
    if g['maxPlayGap'] > 240 or None in g['sogOfficial']: continue
    cnt = [sum(1 for e in g['ev'] if e[3] == t and not (g['type'] == 2 and e[2] >= 5)) for t in (g['home'][0], g['away'][0])]
    if any(abs(c - o) > 1 for c, o in zip(cnt, g['sogOfficial'])): continue
    games.append(g)

TG = []  # team-games
for g in games:
    goals = sorted((e[1], e[3]) for e in g['ev'] if e[0] == 'g' and e[2] <= 3)
    for side, opp, home in ((g['home'], g['away'], True), (g['away'], g['home'], False)):
        tid, oid = side[0], opp[0]
        shots = sorted((e[1], e[5]) for e in g['ev'] if e[3] == tid and e[2] <= 3)
        oshots = sorted(e[1] for e in g['ev'] if e[3] == oid and e[2] <= 3)
        ts = [s for s, _ in shots]
        pts = [0] + ts + [REG]
        i = max(range(len(pts) - 1), key=lambda k: pts[k + 1] - pts[k])
        a, b = pts[i], pts[i + 1]
        def diff(t): return sum(1 for x, w in goals if x <= t and w == tid) - sum(1 for x, w in goals if x <= t and w == oid)
        res = 'W' if side[2] > opp[2] else 'L'
        TG.append(dict(g=g, team=side[1], opp=opp[1], home=home, n=len(ts), a=a, b=b, gap=b - a,
                       d0=diff(a), d1=diff(b), win=res == 'W', shots=shots, oshots=oshots,
                       dmin=[max(-3, min(3, diff(m * 60))) for m in range(61)],
                       po=g['type'] == 3, season=g['gid'][:4]))

# ---------- 1. chance baseline: same shot count, uniform random times ----------
SIM = {}
def sim_max(n, reps=4000):
    if n not in SIM:
        out = []
        for _ in range(reps):
            t = sorted(random.random() * REG for _ in range(n))
            p = [0] + t + [REG]
            out.append(max(p[k + 1] - p[k] for k in range(len(p) - 1)))
        SIM[n] = sorted(out)
    return SIM[n]
for r in TG:
    s = sim_max(r['n'])
    r['pct'] = bisect.bisect_left(s, r['gap']) / len(s)     # share of random games with a shorter longest gap
    r['rmed'] = s[len(s) // 2]

N = len(TG)
print(f'team-games {N} (games {len(games)}; regular {sum(not r["po"] for r in TG)//2}, playoff {sum(r["po"] for r in TG)//2})')
obs_med = sorted(r['gap'] for r in TG)[N // 2]
print(f'median longest drought: real {mmss(obs_med)}  vs random (same shot counts) {mmss(int(sorted(r["rmed"] for r in TG)[N // 2]))}')
for q in (0.9, 0.99, 0.999):
    print(f'  share beyond random {int(q*1000)/10}th percentile: {100*sum(r["pct"] >= q for r in TG)/N:.2f}%  (chance alone: {100*(1-q):.1f}%)')

# ---------- 2. top list with the chance check ----------
print('\nTop 15 regulation droughts, 2009-10 to now (official SOG)')
for r in sorted(TG, key=lambda r: -r['gap'])[:15]:
    g = r['g']
    print(f"{mmss(r['gap']):>6} {r['team']} {'vs' if r['home'] else '@ '} {r['opp']} {g['date']} {'PO' if r['po'] else 'RS'} "
          f"start {r['d0']:+d} end {r['d1']:+d} final {g['home' if r['home'] else 'away'][2]}-{g['away' if r['home'] else 'home'][2]} "
          f"{'W' if r['win'] else 'L'}  team SOG {r['n']}  random median for {r['n']} shots {mmss(int(r['rmed']))}  beyond {100*r['pct']:.2f}% of random")

# ---------- 3. structured voids and the inversion ----------
# control: every team-game with the same (clipped) score diff at the same minute
ctrl = collections.defaultdict(lambda: [0, 0])
for r in TG:
    for m in range(60):
        c = ctrl[(m, r['dmin'][m])]; c[0] += 1; c[1] += r['win']
def ctrl_win(r):
    c = ctrl[(min(r['a'] // 60, 59), max(-3, min(3, r['d0'])))]; return c[1] / c[0]

struct = [r for r in TG if r['pct'] >= 0.99]
def state(d): return 'leading' if d > 0 else 'tied' if d == 0 else 'trailing'
print(f'\nStructured voids (beyond 99% of random): {len(struct)} of {N} = {100*len(struct)/N:.1f}%')
print(f'{"state at start":15} {"n":>5} {"share":>6} {"won":>6} {"expected from score+time":>25} {"home":>6} {"opp SOG/20":>10}')
base_share = collections.Counter(state(r['d0']) for r in TG)
for st in ('leading', 'tied', 'trailing'):
    S = [r for r in struct if state(r['d0']) == st]
    if not S: continue
    won = sum(r['win'] for r in S) / len(S); exp = sum(ctrl_win(r) for r in S) / len(S)
    orate = sum(sum(1 for t in r['oshots'] if r['a'] < t < r['b']) / (r['gap'] / 1200) for r in S) / len(S)
    print(f'{st:15} {len(S):>5} {100*len(S)/len(struct):>5.0f}% {100*won:>5.0f}% {100*exp:>24.0f}% {100*sum(r["home"] for r in S)/len(S):>5.0f}% {orate:>10.1f}')
print('  baseline share of all droughts by start state:', {k: f'{100*v/N:.0f}%' for k, v in base_share.items()})
orate_all = sum(len(r['oshots']) / 3 for r in TG) / N
print(f'  opponent SOG per 20 min, whole game average: {orate_all:.1f}')

# leads during structured voids: held?
L = [r for r in struct if r['d0'] > 0]
print(f'  leading at start: lead still >0 when the drought ended {100*sum(r["d1"] > 0 for r in L)/len(L):.0f}%, won {100*sum(r["win"] for r in L)/len(L):.0f}%')
T = [r for r in struct if r['d0'] < 0]
print(f'  trailing at start: came back to win {sum(r["win"] for r in T)} of {len(T)}')

# ---------- 4. release: shots in the 10 minutes after a structured void ends ----------
def next10(r, t0, five_only):
    return sum(1 for t, sc in r['shots'] if t0 < t <= t0 + 600 and (not five_only or sc == '1551'))
ctrl_rel = collections.defaultdict(lambda: [0, 0, 0])
for r in TG:
    for m in range(0, 50):
        c = ctrl_rel[(m, r['dmin'][m])]; c[0] += 1; c[1] += next10(r, m * 60, False); c[2] += next10(r, m * 60, True)
R = [r for r in struct if r['b'] <= 3000]
print(f'\nRelease: structured voids ending by 50:00, n={len(R)}')
for label, five in (('all situations', False), ('5-on-5 only', True)):
    obs = sum(next10(r, r['b'], five) for r in R) / len(R)
    exp = sum((lambda c: (c[2] if five else c[1]) / c[0])(ctrl_rel[(r['b'] // 60, max(-3, min(3, r['d1'])))]) for r in R) / len(R)
    print(f'  {label:15} shots in next 10 min after the drought: {obs:.2f}  vs teams in same score+minute: {exp:.2f}')

# ---------- 5. trend and clustering ----------
print('\nBy season: SOG/team, share of structured voids, share of droughts >= 20:00')
by = collections.defaultdict(list)
for r in TG:
    if not r['po']: by[r['season']].append(r)
for s in sorted(by):
    S = by[s]
    print(f"  {s}-{str(int(s)+1)[2:]}  {sum(x['n'] for x in S)/len(S):5.1f}  {100*sum(x['pct']>=0.99 for x in S)/len(S):4.1f}%  {100*sum(x['gap']>=1200 for x in S)/len(S):4.1f}%")
ts = collections.Counter((r['team'], f"{r['season']}-{str(int(r['season'])+1)[2:]}") for r in struct if not r['po'])
print('team-seasons with most structured voids:', ts.most_common(8))
print('playoffs: structured-void share', f"{100*sum(r['pct']>=0.99 for r in TG if r['po'])/max(1,sum(r['po'] for r in TG)):.1f}%",
      'vs regular', f"{100*sum(r['pct']>=0.99 for r in TG if not r['po'])/sum(not r['po'] for r in TG):.1f}%")
json.dump([{k: v for k, v in r.items() if k not in ('g', 'shots', 'oshots', 'dmin')} | {'gid': r['g']['gid'], 'date': r['g']['date']} for r in TG],
          open('droughts2.json', 'w'))
