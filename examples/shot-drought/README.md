# Example: The Shot Drought

A test of Methodology Drift on 22,400 NHL games (2009-10 to December 19, 2026, regular season and playoffs). Write-up: [drift.semanticintent.dev/cases/shot-drought/](https://drift.semanticintent.dev/cases/shot-drought/).

| Methodology Drift | Hockey |
|---|---|
| Methodology score (what is demonstrated) | Shots on goal |
| Performance score (how it performs) | The scoreboard |
| Mode | Score state when the void begins |
| The void | A team's longest stretch of regulation time without a shot on goal |

## Results

- **Structure within the void: supported at the extremes.** Droughts beyond the random 99th percentile occur in 2.48% of team-games, against 1% by chance; beyond the 99.9th, 0.42% against 0.1%. In a typical game the longest drought is close to chance (median 8:18 real vs 7:39 random).
- **Framework Inversion: not supported.** Structured voids cluster in the leading state (48% vs 39% of all droughts), but they underperform a same-score, same-minute baseline in every state. Teams that were leading won 71% (expected 81%); tied, 34% (50%); trailing, 16% (23%).
- **Release: supported.** In the ten minutes after a structured void, teams take 6.72 shots, against 5.27 after any shot in the same score and minute (5.14 vs 4.12 at 5-on-5).
- **Not a team trait.** The variance of voids per team-season matches chance (mean 1.87, variance 2.01), and a team's count has no season-to-season correlation (r = 0.0).

The full output is in [results.txt](results.txt).

## Run it

Needs Python 3 (standard library only) and network access.

```bash
python3 crawl.py 2009        # ~22,400 games into extracts2/, one compact JSON per game (about 1.5 hours)
python3 analyze.py           # chance baseline, top droughts, inversion test, season trend
python3 analyze_release.py   # release after a void vs after any shot; team-season clustering
```

- **Data source:** the NHL's public game-centre play-by-play feed, `https://api-web.nhle.com/v1/gamecenter/{gameId}/play-by-play`. It is undocumented and may change.
- **Game IDs:** regular season `YYYY02NNNN`; playoffs `YYYY030RSG` (round, series, game).
- **Re-running later** adds games played since December 19, 2026, so the numbers will move slightly.

## Method notes

- **Window:** regulation only (0:00–60:00), counted from the opening face-off and to the final horn. A goal counts as a shot on goal.
- **Quality filter:** a game is kept only if the shots counted from play-by-play match the official totals within one (shootout attempts excluded), and no gap between two recorded plays exceeds four minutes. Older feeds list some plays out of time order, so times are sorted first. 12 games are excluded.
- **Chance baseline:** for each shot count, 4,000 games with shot times drawn uniformly across 60 minutes (random seed 7).
- **Inversion baseline:** every team-game with the same score difference (clipped to ±3) at the same minute.
- **Release baseline:** the ten minutes after any shot by a team with the same score difference at the same minute.
- **Validation:** the method reproduces Pittsburgh's 37:00 drought in Game 1 of the 2017 Stanley Cup Final (game 2016030411).

## License

The scripts in this folder are licensed under the [MIT License](LICENSE). The README and results text, like the rest of Methodology Drift, are CC BY 4.0 (see the repository [LICENSE](../../LICENSE)).
