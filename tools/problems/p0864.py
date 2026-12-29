"""864. Shortest Path to Get All Keys"""

PROBLEM = dict(
    num=864,
    slug='shortest-path-to-get-all-keys',
    title='Shortest Path to Get All Keys',
    diff='Hard',
    topic='Shortest Path',
    spec=r"""
`@` is the start, `#` a wall, small letters are keys and capital letters their locks. A lock can only be entered with its key. Return the fewest steps to collect all keys, or -1.

**Example**
```
["@.a..","###.#","b.A.B"] → 8
["@..aA","..B#.","....b"] → 6
["@Aa"]                   → -1
```

**Constraints**
* `1 <= m, n <= 30`, 1 to 6 keys
""",
    test=r"""
static ShortestPathAllKeys solution;

TEST(examples) {
    expectEqual(8, solution.shortestPathAllKeys({"@.a..", "###.#", "b.A.B"}));
    expectEqual(6, solution.shortestPathAllKeys({"@..aA", "..B#.", "....b"}));
    expectEqual(-1, solution.shortestPathAllKeys({"@Aa"}));
    expectEqual(1, solution.shortestPathAllKeys({"@a"}));
}
""",
    versions=[
        dict(
            name='Orders of the keys',
            idea='Compute the distances for every order in which the keys can be collected.',
            approach=r"""
**Backtracking over orders.** From the current place, a breadth-first search with the present keys gives the distance to every other key. Try each reachable one next and keep the shortest total. With `k` keys there are up to `k!` orders.

* Time: **O(k! · m · n)** — a search for each partial order.
* Space: **O(m · n)** — one search at each of the `k` levels.
""",
            code=r"""
class ShortestPathAllKeys {
    std::vector<std::string> grid;
    int all = 0;
    int best = 0;

public:
    int shortestPathAllKeys(const std::vector<std::string>& grid) {
        this->grid = grid;
        all = 0;
        best = INT_MAX;
        int start = 0, n = std::ssize(grid[0]);
        for (int i = 0; i < std::ssize(grid) * n; ++i) {
            char x = grid[i / n][i % n];
            if (x == '@') start = i;
            if (std::islower(x)) all |= 1 << (x - 'a');
        }
        collect(start, 0, 0);
        return best == INT_MAX ? -1 : best;
    }

private:
    void collect(int from, int keys, int steps) {
        if (keys == all) best = std::min(best, steps);
        if (keys == all || steps >= best) return;
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<int> distance(m * n, -1);
        distance[from] = 0;
        std::queue<int> queue;
        queue.push(from);
        while (!queue.empty()) {
            int at = queue.front();
            queue.pop();
            char here = grid[at / n][at % n];
            if (std::islower(here) && ((keys >> (here - 'a')) & 1) == 0) {
                collect(at, keys | (1 << (here - 'a')), steps + distance[at]);
                continue;  // passing a new key means collecting it
            }
            for (int d = 0; d < 4; ++d) {
                int r = at / n + (d - 1) % 2, c = at % n + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || distance[r * n + c] >= 0) continue;
                char x = grid[r][c];
                if (x == '#' || (std::isupper(x) && ((keys >> (x - 'A')) & 1) == 0)) continue;
                distance[r * n + c] = distance[at] + 1;
                queue.push(r * n + c);
            }
        }
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, F = G.join(''), all = new Set([...F].filter(x => /[a-z]/.test(x))); let b = Infinity; const V = h => A.grid('grid', G.map(r => [...r].map(x => (x === '#' ? '■' : x === '.' ? '' : x))), { hl: h }), K = i => `${Math.floor(i / n)},${i % n}`; A.step(`Try the keys ${[...all].join(', ')} in every order.`, V({ [K(F.indexOf('@'))]: 'cur' })); (function f(s, k, t) { if (k.length === all.size) { b = Math.min(b, t); A.step(`Order ${k.join(', ')}: ${t} steps in total.`, V(Object.fromEntries(k.map(x => [K(F.indexOf(x)), 'ok']))), A.vars({ best: b })); return; } const D = { [s]: 0 }, Q = [s], r = []; while (Q.length) { const a = Q.shift(), h = F[a]; if (/[a-z]/.test(h) && !k.includes(h)) { r.push([h, a, D[a]]); continue; } const y = Math.floor(a / n), x = a % n; for (const [p, q] of [[y, x + 1], [y, x - 1], [y + 1, x], [y - 1, x]]) { const z = p * n + q; if (p < 0 || q < 0 || p >= m || q >= n || D[z] !== undefined || F[z] === '#' || (/[A-Z]/.test(F[z]) && !k.includes(F[z].toLowerCase()))) continue; D[z] = D[a] + 1; Q.push(z); } } A.step(`${k.length ? `After ${k.join(', ')} with ${t} steps` : 'From the start'}: ${r.length ? `reachable ${r.map(x => `${x[0]} (${x[2]} steps)`).join(', ')}` : 'no new key is reachable'}.`, V({ ...Object.fromEntries(Object.keys(D).map(i => [K(+i), 'sel'])), ...Object.fromEntries(r.map(x => [K(x[1]), 'ok'])), [K(s)]: 'cur' })); r.forEach(x => f(x[1], [...k, x[0]], t + x[2])); })(F.indexOf('@'), [], 0); const o = b < Infinity; A.step(o ? `${b} steps.` : 'Not all keys can be reached.', A.text('Result', o ? b : -1, o ? 'ok' : 'bad'));
}
A.scenario('Two orders', '3 × 5', () => run(['@..aA', '..B#.', '....b']));
A.scenario('Back and through the lock', '3 × 5', () => run(['@.a..', '###.#', 'b.A.B']));
""",
        ),
        dict(
            name='BFS over position and keys',
            idea='The state is the cell together with the set of collected keys, written as bits.',
            approach=r"""
**More states, plain search.** Coming back to a cell can make sense, but only with more keys. So mark `(row, column, keys)` as visited. All steps cost 1, so the breadth-first search finds the shortest way; stop as soon as all bits are set.

* Time: **O(m · n · 2^k)** — `k` keys, at most 64 key sets.
* Space: **O(m · n · 2^k)** — visited states.
""",
            code=r"""
class ShortestPathAllKeys {
public:
    int shortestPathAllKeys(const std::vector<std::string>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), all = 0;
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                char x = grid[r][c];
                if (x == '@') queue.push({r, c, 0});
                if (std::islower(x)) all |= 1 << (x - 'a');
            }
        }
        std::vector<std::vector<std::vector<bool>>> seen(m,
                                                         std::vector<std::vector<bool>>(n, std::vector<bool>(all + 1)));
        std::vector<std::vector<int>> directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (int steps = 1; !queue.empty(); ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                std::vector<int> s = std::move(queue.front());
                queue.pop();
                for (const std::vector<int>& d : directions) {
                    int r = s[0] + d[0], c = s[1] + d[1], keys = s[2];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r][c] == '#') continue;
                    char x = grid[r][c];
                    if (std::isupper(x) && ((keys >> (x - 'A')) & 1) == 0) continue;
                    if (std::islower(x)) keys |= 1 << (x - 'a');
                    if (keys == all) return steps;
                    if (seen[r][c][keys]) continue;
                    seen[r][c][keys] = true;
                    queue.push({r, c, keys});
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, F = G.join(''), all = [...F].reduce((s, x) => s | (/[a-z]/.test(x) ? 1 << x.charCodeAt(0) - 97 : 0), 0), nm = k => [...'abcdef'].filter((_, i) => k >> i & 1).join(', ') || 'none'; let L = []; G.forEach((r, i) => [...r].forEach((x, j) => { if (x === '@') L.push([i, j, 0]); })); const S = new Set([L[0].join()]); A.step(`Collect the keys ${nm(all)}.`, A.grid('grid', G.map(r => [...r].map(x => (x === '#' ? '■' : x === '.' ? '' : x))), { hl: { [`${L[0][0]},${L[0][1]}`]: 'cur' } })); const V = h => A.grid('grid', G.map(r => [...r].map(x => (x === '#' ? '■' : x === '.' ? '' : x))), { hl: h }); for (let st = 1; L.length; st++) { const N = [], got = []; let end = null; for (const [a, b, k0] of L) for (const [x, y] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) { const r = a + x, c = b + y; let k = k0; if (end || r < 0 || c < 0 || r >= m || c >= n || G[r][c] === '#') continue; const q = G[r][c]; if (/[A-Z]/.test(q) && !(k >> q.charCodeAt(0) - 65 & 1)) continue; if (/[a-z]/.test(q) && !(k >> q.charCodeAt(0) - 97 & 1)) { k |= 1 << q.charCodeAt(0) - 97; got.push(q); } if (k === all) { end = [r, c]; continue; } const z = `${r},${c},${k}`; if (S.has(z)) continue; S.add(z); N.push([r, c, k]); } const h = Object.fromEntries(N.map(s => [`${s[0]},${s[1]}`, s[2] ? 'alt' : 'cur'])); if (end) { A.step(`Step ${st}: the last key is found.`, V({ ...h, [end.join(',')]: 'ok' })); A.step(`${st} steps.`, A.text('Result', st, 'ok')); return; } L = N; A.step(N.length ? `Step ${st}: ${N.length} new state${N.length > 1 ? 's' : ''}.${got.length ? ` Key ${[...new Set(got)].join(', ')} is picked up.` : ''}` : `Step ${st}: nothing new can be reached.`, V(h), A.arr('key sets at the front', [...new Set(N.map(s => nm(s[2])))], { noIdx: true })); } A.step('Not all keys can be reached.', A.text('Result', -1, 'bad'));
}
A.scenario('Back and through the lock', '3 × 5', () => run(['@.a..', '###.#', 'b.A.B']));
A.scenario('Key behind its own lock', '1 × 5', () => run(['..@Aa']));
""",
        ),
    ],
)
