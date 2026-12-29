"""1319. Number of Operations to Make Network Connected"""

PROBLEM = dict(
    num=1319,
    slug='number-of-operations-to-make-network-connected',
    title='Number of Operations to Make Network Connected',
    diff='Medium',
    topic='Union Find',
    spec=r"""
`n` computers are linked by cables. You may unplug a cable and use it between any two computers. Return the minimum number of moves to connect all, or -1 if it is impossible.

**Example**
```
n = 4, [[0,1],[0,2],[1,2]]             → 1
n = 6, [[0,1],[0,2],[0,3],[1,2],[1,3]] → 2
n = 6, [[0,1],[0,2],[0,3],[1,2]]       → -1
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static ConnectNetwork solution;

TEST(examples) {
    expectEqual(1, solution.makeConnected(4, {{0, 1}, {0, 2}, {1, 2}}));
    expectEqual(2, solution.makeConnected(6, {{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}}));
    expectEqual(-1, solution.makeConnected(6, {{0, 1}, {0, 2}, {0, 3}, {1, 2}}));
    expectEqual(0, solution.makeConnected(1, {}));
}
""",
    versions=[
        dict(
            name='Count components with DFS',
            idea='Start a search at every computer not visited yet; each start is one component.',
            approach=r"""
**Graph search.** Build neighbour lists, visit everything reachable from an unvisited computer, and count the starts.

* Time: **O(n + e)** — every computer and cable once.
* Space: **O(n + e)** — neighbour lists.
""",
            code=r"""
class ConnectNetwork {
public:
    int makeConnected(int n, const std::vector<std::vector<int>>& connections) {
        if (std::ssize(connections) < n - 1) return -1;
        std::vector<std::vector<int>> adj(n);
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }
        std::vector<bool> seen(n);
        int parts = 0;
        std::stack<int> stack;
        for (int i = 0; i < n; ++i) {
            if (seen[i]) continue;
            ++parts;
            seen[i] = true;
            stack.push(i);
            while (!stack.empty()) {
                for (int y : adj[takeTop(stack)]) {
                    if (seen[y]) continue;
                    seen[y] = true;
                    stack.push(y);
                }
            }
        }
        return parts - 1;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, E) {
  const N = [...Array(n).keys()].map(i => ({ id: i })), s = {}; let c = 0; A.step(`${E.length} cables are enough for ${n} computers. Count the parts.`, A.graph('network', N, E));
  for (let i = 0; i < n; i++) { if (s[i]) continue; c++; const q = [i], g = [i]; s[i] = 'cur'; while (q.length) { const x = q.pop(); E.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y >= 0 && !s[y]) { s[y] = 'cur'; q.push(y); g.push(y); } }); } A.step(`Search from ${i} reaches {${g}}: part number ${c}.`, A.graph('network', N, E, { hl: s }), A.vars({ parts: c })); g.forEach(x => (s[x] = 'sel')); }
  A.step(`Answer: ${c - 1}.`, A.text('Result', c - 1, 'ok'));
}
A.scenario('Two computers without a cable', 'n = 6', () => run(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]));
""",
        ),
        dict(
            name='Count components',
            idea='With at least n − 1 cables, every move joins two separate parts.',
            approach=r"""
**Enough cables is all that matters.** `n` computers need `n - 1` cables. If there are that many, every cable missing between components exists as a spare inside one. So the answer is the number of components minus 1. Union–find counts components: each successful union
reduces them by one.

* Time: **O(n + e · α(n))** — nearly linear.
* Space: **O(n)** — the parents.
""",
            code=r"""
class ConnectNetwork {
public:
    int makeConnected(int n, const std::vector<std::vector<int>>& connections) {
        if (std::ssize(connections) < n - 1) return -1;
        std::vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        int parts = n;
        for (const std::vector<int>& c : connections) {
            int a = find(parent, c[0]), b = find(parent, c[1]);
            if (a == b) continue;
            parent[a] = b;
            --parts;
        }
        return parts - 1;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(n, E) {
  const N = [...Array(n).keys()].map(i => ({ id: i })), p = [...Array(n).keys()], f = x => { while (p[x] !== x) x = p[x]; return x; }; let c = n, sp = 0; A.step(`${n} computers need at least ${n - 1} cables; there are ${E.length}.`, A.graph('network', N, E)); if (E.length < n - 1) { A.step('Too few cables, wherever they are plugged in.', A.graph('network', N, E, { hl: Object.fromEntries(N.map(x => [x.id, 'bad'])) })); A.step('Impossible.', A.vars({ cables: E.length, needed: n - 1 })); A.step('Return -1.', A.text('Result', -1, 'bad')); return; }
  E.forEach(([a, b], i) => { const x = f(a), y = f(b), j = x !== y; if (j) { p[x] = y; c--; } else sp++; A.step(j ? `${a}–${b} joins two parts: ${c} left.` : `${a}–${b} is inside one part: a spare cable.`, A.graph('network', N, E.slice(0, i + 1), { hl: { [a]: j ? 'ok' : 'alt', [b]: j ? 'ok' : 'alt' } }), A.vars({ parts: c, 'spare cables': sp })); });
  A.step(`${c} parts need ${c - 1} move${c === 2 ? '' : 's'}.`, A.text('Result', c - 1, 'ok'));
}
A.scenario('Two computers without a cable', 'n = 6', () => run(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]));
A.scenario('Too few cables', 'n = 6', () => run(6, [[0, 1], [0, 2], [0, 3], [1, 2]]));
""",
        ),
    ],
)
