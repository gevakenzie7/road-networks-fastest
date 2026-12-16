import os
from heapq import heappush, heappop


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    p = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(t):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        # Counting-sort roads by start node into one flat packed list.
        # Packed road: (target << 20) | weight, weight < 2**20.
        deg = [0] * (n + 1)
        q = p
        end = p + 3 * m
        while q < end:
            u = nums[q]
            if u != nums[q + 1]:
                deg[u + 1] += 1
            q += 3
        for i in range(n):
            deg[i + 1] += deg[i]
        roads = [0] * deg[n]
        cursor = deg[:]
        q = p
        while q < end:
            u = nums[q]
            v = nums[q + 1]
            if u != v:
                roads[cursor[u]] = (v << 20) | nums[q + 2]
                cursor[u] += 1
            q += 3
        p = end

        inf = 1 << 62
        dist = [inf] * n
        settled = bytearray(n)
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                push(heap, h)
        count = 0
        total = 0
        while heap:
            packed = pop(heap)
            u = packed & 8191
            d = packed >> 13
            if d != dist[u] or settled[u]:
                continue
            settled[u] = 1
            count += 1
            total += d
            if count == n:
                break
            for i in range(deg[u], deg[u + 1]):
                road = roads[i]
                v = road >> 20
                if not settled[v]:
                    nd = d + (road & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(result)


assert solve(b"1\n2 1 1\n0\n0 1 7\n") == "2 7\n"
assert solve(b"1\n3 2 1\n0\n0 1 5\n1 2 6\n") == "3 16\n"

if __name__ == "__main__":
    main()
