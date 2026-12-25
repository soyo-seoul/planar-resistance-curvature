"""Reconstruct tree multisets without consulting the stored certificates."""
import json
import gzip
import random
from verify import ROOT, catalogue, decode, bad_cut, cycle, trees_ok


def search(s, graph):
    edges = [(i, j) for i in graph for j in range(i) if j in graph[i]]
    rng = random.Random(s)
    for base in (2, 1.3, 4):
        degrees = [0]*len(graph)
        trees = []
        for _ in range(220):
            rng.shuffle(edges)
            weights = [base**(d-min(degrees)) for d in degrees]
            labels = list(graph)
            tree = []
            # Kruskal with penalties for overused endpoints.
            for i, j in sorted(edges, key=lambda e: weights[e[0]]+weights[e[1]]):
                a, b = labels[i], labels[j]
                if a == b:
                    continue
                labels = [b if k == a else k for k in labels]
                tree.append([i, j])
                degrees[i] += 1
                degrees[j] += 1
                if len(tree) == len(graph)-1:
                    break
            trees.append(tree)
            if max(degrees) < 2*len(trees):
                return trees
    raise RuntimeError(f"Unresolved graph {s}")


def main():
    hashes = dict(line.split() for line in (ROOT/"inputs.sha256").read_text().splitlines())
    result = {}
    for n in range(3, 10):
        for s in catalogue(n, hashes[f"p{n}.g6"].lower()):
            g = decode(s, n)
            if min(map(len, g.values())) < 2 or cycle(g, 0, set(g)-{0}) or bad_cut(g):
                continue
            result[s] = search(s, g)
            trees_ok(g, result[s])
    assert len(result) == 766
    print("Validated", len(result), "regenerated certificates")
    print("Same tree lists as archive:", result == json.loads(
        gzip.decompress((ROOT/"trees.json.gz").read_bytes())))


if __name__ == "__main__":
    main()
