import os
from _heapq import heappop, heappush
from _json import make_scanner


class _ScanContext:
    object_hook = None
    object_pairs_hook = None
    parse_constant = None
    parse_int = int
    parse_float = float
    strict = True
    memo = {}


def _parse_integers(blob):
    try:
        table = bytes.maketrans(b" \n", b",,")
        body = blob.translate(table).strip(b",")
        json_text = (b"[" + body + b"]").decode("ascii")
        values, pos = make_scanner(_ScanContext())(json_text, 0)
        if pos != len(json_text):
            raise ValueError
        return values
    except Exception:
        return list(map(int, blob.split()))


def solve():
    src_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    dst_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_file = ""
    for fname in os.listdir(src_dir):
        if fname.endswith(".in"):
            in_file = fname
            break

    with open(os.path.join(src_dir, in_file), "rb") as handle:
        tokens = _parse_integers(handle.read())

    num_maps = tokens[0]
    cursor = 1
    lines = []
    add_line = lines.append
    push_heap = heappush
    pop_heap = heappop
    BIG = 1 << 58
    NODE_MASK = 8191

    for _ in range(num_maps):
        node_count = tokens[cursor]
        road_count = tokens[cursor + 1]
        hub_count = tokens[cursor + 2]
        cursor += 3

        if road_count == 0:
            cursor += hub_count
            add_line(f"{hub_count} 0")
            continue
        if hub_count == node_count:
            cursor += hub_count + 3 * road_count
            add_line(f"{node_count} 0")
            continue

        pq = tokens[cursor : cursor + hub_count]
        cursor += hub_count
        distances = [BIG] * node_count
        for hub in pq:
            distances[hub] = hub
        if hub_count > 1:
            pq.sort()

        graph = [[] for _ in range(node_count)]
        stop = cursor + 3 * road_count
        for src, dst, weight in zip(
            tokens[cursor:stop:3],
            tokens[cursor + 1 : stop : 3],
            tokens[cursor + 2 : stop : 3],
        ):
            if src != dst and distances[dst] is BIG:
                graph[src].append((weight << 13) | dst)
        cursor = stop

        visited = 0
        shifted_sum = 0
        while pq:
            item = pop_heap(pq)
            cur = item & NODE_MASK
            if item != distances[cur]:
                continue
            base = item - cur
            shifted_sum += base
            visited += 1
            if visited == node_count:
                break
            for edge in graph[cur]:
                cand = base + edge
                nxt = edge & NODE_MASK
                if cand < distances[nxt]:
                    distances[nxt] = cand
                    push_heap(pq, cand)

        add_line(f"{visited} {shifted_sum >> 13}")

    os.makedirs(dst_dir, exist_ok=True)
    out_file = os.path.join(dst_dir, in_file[:-3] + ".out")
    with open(out_file, "wb") as handle:
        handle.write(("\n".join(lines) + "\n").encode())


if __name__ == "__main__":
    solve()
