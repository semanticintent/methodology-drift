import runpy, collections, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path('analyze.py')
TG, struct, next10 = ns['TG'], ns['struct'], ns['next10']
# control: 10 min after ANY shot, same score diff (clipped) and minute
def diffat(r, t):
    return r['dmin'][min(t // 60, 60)]
ctrl = collections.defaultdict(lambda: [0, 0, 0])
for r in TG:
    for t, sc in r['shots']:
        if t <= 3000:
            c = ctrl[(t // 60, diffat(r, t))]; c[0] += 1; c[1] += next10(r, t, False); c[2] += next10(r, t, True)
R = [r for r in struct if r['b'] <= 3000]
for label, five in (('all situations', False), ('5-on-5 only', True)):
    obs = sum(next10(r, r['b'], five) for r in R) / len(R)
    exp = sum((lambda c: (c[2] if five else c[1]) / c[0])(ctrl[(r['b'] // 60, diffat(r, r['b']))]) for r in R) / len(R)
    print(f'release, {label}: after void {obs:.2f}  vs after any shot, same score+minute {exp:.2f}')
# does the drought end near a period start?
print('voids ending in first 3 min of a period:', f"{100*sum((r['b'] % 1200) < 180 for r in R)/len(R):.0f}%", '(uniform would be 15%)')
# team-season clustering vs Poisson
cnt = collections.Counter((r['team'], r['season']) for r in struct if not r['po'])
tsg = collections.Counter((r['team'], r['season']) for r in TG if not r['po'])
xs = [cnt[k] for k in tsg]; m = sum(xs) / len(xs); v = sum((x - m) ** 2 for x in xs) / len(xs)
print(f'team-seasons {len(xs)}: mean {m:.2f}, variance {v:.2f} (Poisson/chance would have variance = mean); max {max(xs)}')
# team identity: same team, consecutive seasons correlation
import statistics
pairs = [(cnt[(t, s)], cnt[(t, str(int(s) + 1))]) for (t, s) in tsg if (t, str(int(s) + 1)) in tsg]
print('season-to-season correlation of a team\'s void count:', round(statistics.correlation(*zip(*pairs)), 2), 'pairs', len(pairs))
