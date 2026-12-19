import os
from _heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_name = ""
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break

    with open(os.path.join(in_dir, in_name), "rb") as f:
        nums = list(map(int, f.read().split()))

    t = nums[0]
    idx = 1
    out = []
    inf = 1 << 62
    push = heappush
    pop = heappop

    for _ in range(t):
        n = nums[idx]
        m = nums[idx + 1]
        s = nums[idx + 2]
        idx += 3

        if m == 0:
            out.append(f"{s} 0")
            idx += s
            continue
        if s == n:
            out.append(f"{n} 0")
            idx += s + 3 * m
            continue

        heap = nums[idx : idx + s]
        idx += s
        if s > 1:
            heap.sort()

        end = idx + 3 * m
        adj = [[] for _ in range(n)]
        it = iter(nums[idx:end])
        for u, v, w in zip(it, it, it):
            adj[u].append((w << 13) | v)
        idx = end

        dist = [inf] * n
        for h in heap:
            dist[h] = h

        settled = 0
        total = 0
        while heap:
            entry = pop(heap)
            u = entry & 0x1FFF
            if entry != dist[u]:
                continue
            d_s = entry - u
            settled += 1
            total += d_s
            if settled == n:
                break
            for e in adj[u]:
                nv = d_s + e
                v = e & 0x1FFF
                if nv < dist[v]:
                    dist[v] = nv
                    push(heap, nv)

        out.append(f"{settled} {total >> 13}")

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
