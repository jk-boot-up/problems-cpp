"""2013. Detect Squares"""

PROBLEM = dict(
    num=2013,
    slug='detect-squares',
    title='Detect Squares',
    diff='Medium',
    topic='Design',
    spec=r"""
`add(point)` adds a point; equal points count several times. `count(point)` returns in how many ways three added points form a square with the given point whose sides are parallel to the axes and longer than 0.

**Example**
```
add (3,10), (11,2), (3,2): count(11,10) → 1, count(14,8) → 0
add (11,2): count(11,10) → 2
```

**Constraints**
* coordinates from 0 to 1000, up to `3000` calls
""",
    test=r"""
TEST(examples) {
    DetectSquares d;
    d.add({3, 10});
    d.add({11, 2});
    d.add({3, 2});
    expectEqual(1, d.count({11, 10}));
    expectEqual(0, d.count({14, 8}));
    d.add({11, 2});
    expectEqual(2, d.count({11, 10}));
    d.add({19, 2});
    d.add({19, 10});
    expectEqual(4, d.count({11, 10}));
    expectEqual(0, DetectSquares().count({0, 0}));
}
""",
    versions=[
        dict(
            name='Opposite corner',
            idea='Try every added point as the opposite corner of the square.',
            approach=r"""
**Diagonals.** A point `(a, b)` lies opposite if `|a - x| = |b - y| > 0`. The other two corners are then `(a, y)` and `(x, b)`. Equal points are stored several times in the list, so only the counts of these two are multiplied.

* Time: **O(p)** — per `count` for `p` added points; `add` takes O(1).
* Space: **O(p)** — the list and the counts.
""",
            code=r"""
class DetectSquares {
    std::vector<std::vector<int>> points;
    MyHashMap<int, int> at;

public:
    DetectSquares() {}

    void add(const std::vector<int>& point) {
        points.push_back(point);
        ++at[1001 * point[0] + point[1]];
    }

    int count(const std::vector<int>& point) {
        int total = 0;
        for (const std::vector<int>& p : points) {
            if (p[0] == point[0] || std::abs(p[0] - point[0]) != std::abs(p[1] - point[1])) continue;
            total += at.getOrDefault(1001 * p[0] + point[1], 0) * at.getOrDefault(1001 * point[0] + p[1], 0);
        }
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const P = [], L = () => P.map(p => `(${p})`); A.step('No points yet.', A.arr('points', L())); for (const [o, x, y] of O) { if (o === 'add') { P.push([x, y]); A.step(`add(${x}, ${y}).`, A.arr('points', L(), { hl: { [P.length - 1]: 'cur' } })); continue; } const c = (a, b) => P.filter(p => p[0] === a && p[1] === b).length; let t = 0; P.forEach(([a, b], i) => { if (a === x || Math.abs(a - x) !== Math.abs(b - y)) return; const k = c(a, y) * c(x, b); t += k; A.step(`count(${x}, ${y}): (${a}, ${b}) lies opposite. Corners (${a}, ${y}) and (${x}, ${b}): ${c(a, y)} · ${c(x, b)} = ${k}.`, A.arr('points', L(), { hl: { [i]: 'cur', ...Object.fromEntries(P.flatMap((p, j) => ((p[0] === a && p[1] === y) || (p[0] === x && p[1] === b) ? [[j, 'ok']] : []))) } })); }); A.step(`count(${x}, ${y}) = ${t}.`, A.arr('points', L()), A.text('Result', t, t ? 'ok' : 'bad')); }
}
A.scenario('One square, then two', '7 calls', () => run([['add', 3, 10], ['add', 11, 2], ['add', 3, 2], ['count', 11, 10], ['count', 14, 8], ['add', 11, 2], ['count', 11, 10]]));
""",
        ),
        dict(
            name='Partners in the same column',
            idea='A second corner with the same x fixes the side length; then only two squares are possible.',
            approach=r"""
**Walk along the column.** A table counts the points at each place. For every `y2` in the column of the query, the side is `|y2 - y|`. The two other corners lie to the left or to the right by that distance; multiply the three counts.

* Time: **O(C)** — per `count`, with `C = 1001` places in the column; `add` takes O(1).
* Space: **O(C²)** — the table.
""",
            code=r"""
class DetectSquares {
    std::vector<std::vector<int>> at = std::vector<std::vector<int>>(1001, std::vector<int>(1001));

public:
    DetectSquares() {}

    void add(const std::vector<int>& point) { ++at[point[0]][point[1]]; }

    int count(const std::vector<int>& point) {
        int x = point[0], y = point[1], total = 0;
        for (int y2 = 0; y2 <= 1000; ++y2) {
            int side = std::abs(y2 - y);
            if (side == 0 || at[x][y2] == 0) continue;
            if (x >= side) total += at[x][y2] * at[x - side][y] * at[x - side][y2];
            if (x + side <= 1000) total += at[x][y2] * at[x + side][y] * at[x + side][y2];
        }
        return total;
    }
};
""",
            trace=r"""
function run(O) {
  const n = 6, G = [...Array(n)].map(() => new Array(n).fill('')); const V = h => A.grid('points (row y, column x)', G, { hl: h }), c = (x, y) => (G[y]?.[x] || 0); A.step('No points yet.', V({})); for (const [o, x, y] of O) { if (o === 'add') { G[y][x] = c(x, y) + 1; A.step(`add(${x}, ${y}).`, V({ [`${y},${x}`]: 'cur' })); continue; } let t = 0, any = false; for (let q = 0; q < n; q++) { if (q === y || !c(x, q)) continue; any = true; const s = Math.abs(q - y); for (const z of [x - s, x + s]) { if (z < 0 || z >= n) continue; const k = c(x, q) * c(z, y) * c(z, q); t += k; A.step(`count(${x}, ${y}): partner (${x}, ${q}), side ${s} to the ${z < x ? 'left' : 'right'}: ${c(x, q)} · ${c(z, y)} · ${c(z, q)} = ${k}.`, V({ [`${y},${x}`]: 'cur', [`${q},${x}`]: 'ok', [`${y},${z}`]: c(z, y) ? 'ok' : 'bad', [`${q},${z}`]: c(z, q) ? 'ok' : 'bad' })); } } A.step(any ? `count(${x}, ${y}) = ${t}.` : `count(${x}, ${y}): no other point in this column.`, V({ [`${y},${x}`]: 'cur' }), A.text('Result', t, t ? 'ok' : 'bad')); }
}
A.scenario('One square, then two', '7 calls', () => run([['add', 1, 4], ['add', 4, 1], ['add', 1, 1], ['count', 4, 4], ['count', 5, 3], ['add', 4, 1], ['count', 4, 4]]));
A.scenario('Squares on both sides', '6 calls', () => run([['add', 2, 0], ['add', 0, 0], ['add', 0, 2], ['add', 4, 0], ['add', 4, 2], ['count', 2, 2]]));
""",
        ),
    ],
)
