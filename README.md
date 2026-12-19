# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/tkwsnb/makefun-road-networks-fastest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/tkwsnb/makefun-road-networks-fastest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## Approach

- **One-shot integer parsing**: reads the `.in` file as raw bytes, splits and maps `int` once into a flat list, and walks it with an index pointer.
- **Packed-integer adjacency and heap entries**: packs each directed road as `(w << 13) | v` and each distance/heap entry as `(dist << 13) | node`, so edge relaxation is a single integer addition and mask with plain integer comparisons in the heap.
- **Multi-source Dijkstra over C `_heapq`**: imports only `os` and `from _heapq import heappop, heappush` to avoid Python stdlib compile overhead, binds hot names to locals, skips adjacency construction when `M == 0` or `S == N`, and exits early as soon as all `N` nodes are settled.

## Run it

```bash
python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
