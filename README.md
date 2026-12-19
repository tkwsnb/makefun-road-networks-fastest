# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/tkwsnb/makefun-road-networks-fastest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/tkwsnb/makefun-road-networks-fastest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## Approach

- **One-shot integer parsing:** Reads the entire `.in` file as raw bytes, splits and maps all tokens to integers once, and walks the resulting list with an index pointer.
- **Packed-integer adjacency & heap entries:** Packs directed roads as `(weight << 13) | target` and heap/distance entries as `(distance << 13) | node` (valid for `N <= 5000 < 8192`). Relaxing an edge reduces to a single addition `(entry - u) + edge`, avoiding tuple allocation and bit shifts inside the Dijkstra loop, while skipping self-loops, edges into hubs, and trivial maps (`M == 0` or `S == N`).
- **Multi-source Dijkstra over C `_heapq`:** Imports only `os` and `_heapq` (`heappush`, `heappop`) to avoid pure-Python stdlib import overhead, seeds all hubs at distance 0 simultaneously, skips stale heap entries, and exits early as soon as all `N` nodes are settled.

## Run it

```bash
python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
