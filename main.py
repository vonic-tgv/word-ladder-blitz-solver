import os, sys
from collections import defaultdict

def solve_case(start, target, words):
    index = {w: i for i, w in enumerate(words)}
    if start not in index or target not in index:
        return '-1'
    s, t = index[start], index[target]
    if s == t:
        return start
    buckets = defaultdict(list)
    for i, w in enumerate(words):
        for j in range(len(w)):
            buckets[(j, w[:j] + w[j+1:])].append(i)
    parent = [-2] * len(words)
    parent[s] = -1
    queue = [s]
    head = 0
    while head < len(queue):
        u = queue[head]; head += 1
        w = words[u]
        for j in range(len(w)):
            key = (j, w[:j] + w[j+1:])
            bucket = buckets.get(key)
            if not bucket:
                continue
            buckets[key] = []
            for v in bucket:
                if parent[v] == -2:
                    parent[v] = u
                    if v == t:
                        path = []
                        while v != -1:
                            path.append(words[v]); v = parent[v]
                        return ' '.join(reversed(path))
                    queue.append(v)
    return '-1'

def main():
    inp = '/input/input.txt'
    out = '/output/output.txt'
    if not os.path.exists(inp):
        inp = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
        out = sys.argv[2] if len(sys.argv) > 2 else 'output.txt'
    with open(inp) as f:
        toks = f.read().split()
    if not toks:
        return
    it = iter(toks)
    t = int(next(it))
    answers = []
    for _ in range(t):
        n = int(next(it)); start = next(it); target = next(it)
        words = [next(it) for _ in range(n)]
        answers.append(solve_case(start, target, words))
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, 'w') as f:
        f.write('\n'.join(answers) + '\n')

if __name__ == '__main__':
    main()
