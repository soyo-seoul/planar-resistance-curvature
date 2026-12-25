"""Check the lower bound using pinned McKay data and integer tree certificates."""
import gzip
import hashlib
import json
from itertools import combinations
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
BASE = "https://users.cecs.anu.edu.au/~bdm/data/"
if not __debug__:
    raise SystemExit("Assertions required. Run without -O.")


def catalogue(n, digest):
    path = ROOT / f"p{n}.g6"
    if not path.exists():
        with urlopen(BASE + f"planar_conn.{n}.g6", timeout=60) as response:
            data = response.read()
        assert hashlib.sha256(data).hexdigest() == digest
        path.write_bytes(data)
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, path
    return data.decode("ascii").splitlines()


def decode(s, n):
    assert ord(s[0]) == 63 + n and len(s) == 1 + (n*(n-1)+11)//12
    graph = {i: set() for i in range(n)}
    k = 0
    for j in range(n):
        for i in range(j):
            if (ord(s[1+k//6])-63) & (32 >> (k%6)):
                graph[i].add(j)
                graph[j].add(i)
            k += 1
    return graph


def trees_ok(graph, trees):
    degree = [0]*len(graph)
    for tree in trees:
        parent = list(range(len(graph)))

        def root(i):
            while parent[i] != i:
                i = parent[i]
            return i

        assert len(tree) == len(graph)-1
        for u, v in tree:
            assert type(u) is type(v) is int and u in graph and v in graph[u]
            assert root(u) != root(v)
            parent[root(u)] = root(v)
            degree[u] += 1
            degree[v] += 1
    assert max(degree) < 2*len(trees)


def bad_cut(graph):
    for k in range(1, (len(graph)+1)//2):
        for removed in combinations(graph, k):
            unseen = set(graph).difference(removed)
            count = 0
            while unseen:
                count += 1
                if count > k:
                    return True
                stack = [unseen.pop()]
                while stack:
                    new = graph[stack.pop()] & unseen
                    unseen -= new
                    stack.extend(new)
    return False


def cycle(graph, i, rest):
    if not rest:
        return 0 in graph[i]
    return any(cycle(graph, j, rest-{j}) for j in graph[i] & rest)


def main():
    cert = json.loads(gzip.decompress((ROOT/"trees.json.gz").read_bytes()))
    assert len(cert) == 766
    hashes = dict(line.split() for line in (ROOT/"inputs.sha256").read_text().splitlines())
    print("n total Hamiltonian trees excluded")
    expected = [(2,1,0),(6,3,0),(20,7,0),(99,36,0),(646,221,4),
                (5974,2184,40),(71885,26985,722)]
    for n, target in enumerate(expected, 3):
        rows = catalogue(n, hashes[f"p{n}.g6"].lower())
        assert len(set(rows)) == len(rows) == target[0]
        t = h = 0
        for s in rows:
            graph = decode(s, n)
            if min(map(len, graph.values())) < 2:
                continue
            if cycle(graph, 0, set(graph)-{0}):
                h += 1
            elif s in cert:
                trees_ok(graph, cert.pop(s))
                assert not bad_cut(graph)
                t += 1
            else:
                assert bad_cut(graph), s
        assert (len(rows),h,t) == target
        print(n, len(rows), h, t, len(rows)-h-t, flush=True)
    assert not cert


if __name__ == "__main__":
    main()
    import witness
    print("PASS")
