import os
from _heapq import heappop, heappush
from _json import make_scanner


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_name = ""
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    with open(os.path.join(in_dir, in_name), "rb") as f:
        raw = f.read()
    try:
        class _Ctx:
            object_hook = None
            parse_int = int
            parse_float = float
            parse_constant = None
            strict = True
            object_pairs_hook = None
            memo = {}

        text = (
            b"["
            + raw.translate(bytes.maketrans(b" \n", b",,")).strip(b",")
            + b"]"
        ).decode("ascii")
        nums, end = make_scanner(_Ctx())(text, 0)
        if end != len(text):
            raise ValueError
    except Exception:
        nums = list(map(int, raw.split()))

    t = nums[0]
    idx = 1
    out = []
    out_append = out.append
    push = heappush
    pop = heappop
    inf = 1 << 58
    mask = 8191

    for _ in range(t):
        n = nums[idx]
        m = nums[idx + 1]
        s = nums[idx + 2]
        idx += 3
        if m == 0:
            idx += s
            out_append(f"{s} 0")
            continue
        if s == n:
            idx += s + 3 * m
            out_append(f"{n} 0")
            continue

        heap = nums[idx : idx + s]
        idx += s
        dist = [inf] * n
        for h in heap:
            dist[h] = h
        if s > 1:
            heap.sort()

        adj = [[] for _ in range(n)]
        end = idx + 3 * m
        for u, v, w in zip(
            nums[idx:end:3], nums[idx + 1 : end : 3], nums[idx + 2 : end : 3]
        ):
            if u != v and dist[v] is inf:
                adj[u].append((w << 13) | v)
        idx = end

        settled = 0
        total = 0
        while heap:
            entry = pop(heap)
            u = entry & mask
            if entry != dist[u]:
                continue
            d_shifted = entry - u
            total += d_shifted
            settled += 1
            if settled == n:
                break
            for e in adj[u]:
                ne = d_shifted + e
                v = e & mask
                if ne < dist[v]:
                    dist[v] = ne
                    push(heap, ne)

        out_append(f"{settled} {total >> 13}")

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, in_name[:-3] + ".out"), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
