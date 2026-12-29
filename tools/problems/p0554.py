"""554. Brick Wall"""

PROBLEM = dict(
    num=554,
    slug='brick-wall',
    title='Brick Wall',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
`wall[i]` lists the brick widths of row `i`; all rows have the same total width. A vertical line (not along the outer edges) crosses a brick unless it runs through the edge between two bricks. Return the fewest crossed bricks.

**Example**
```
[[1,2,2,1],[3,1,2],[1,3,2],[2,4],[3,1,2],[1,3,1,1]] → 2
[[1],[1],[1]]                                       → 3
```

**Constraints**
* up to `10^4` rows, `2 * 10^4` bricks
""",
    test=r"""
static BrickWall solution;

TEST(examples) {
    expectEqual(2, solution.leastBricks({{1, 2, 2, 1}, {3, 1, 2}, {1, 3, 2}, {2, 4}, {3, 1, 2}, {1, 3, 1, 1}}));
    expectEqual(3, solution.leastBricks({{1}, {1}, {1}}));
    expectEqual(0, solution.leastBricks({{1, 1}, {1, 1}}));
}
""",
    versions=[
        dict(
            name='Test every position',
            idea='For each unit of the width, count the rows without an edge there.',
            approach=r"""
**Brute force.** For each possible position, walk through each row to see whether an edge lies exactly there. Only usable for small widths; positions without any edge need no test, so candidates are taken from the rows themselves.

* Time: **O(b²)** — each of `b` edges is compared with all bricks.
* Space: **O(1)**
""",
            code=r"""
class BrickWall {
public:
    int leastBricks(const std::vector<std::vector<int>>& wall) {
        int best = std::ssize(wall);
        for (const std::vector<int>& row : wall) {
            int at = 0;
            for (int i = 0; i < std::ssize(row) - 1; ++i) {
                at += row[i];
                best = std::min(best, crossed(wall, at));
            }
        }
        return best;
    }

private:
    int crossed(const std::vector<std::vector<int>>& wall, int position) {
        int count = 0;
        for (const std::vector<int>& row : wall) {
            int at = 0;
            for (int width : row)
                if ((at += width) >= position) break;
            if (at != position) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(W) {
  const w = W[0].reduce((a, b) => a + b), E = W.map(r => { let p = 0; return r.slice(0, -1).map(x => (p += x)); }), G = W.map(r => r.flatMap(x => [...Array(x).keys()].map(i => (i ? '' : x)))); let b = W.length; const P = [...new Set(E.flat())].sort((x, y) => x - y); A.step('Test each edge position as the line.', A.grid('wall', G)); P.forEach(p => { const c = E.map(e => !e.includes(p)), n = c.filter(Boolean).length; b = Math.min(b, n); A.step(`Line before column ${p}: crosses ${n} brick${n === 1 ? '' : 's'}.`, A.grid('wall', G, { hl: Object.fromEntries(c.map((x, i) => [`${i},${p}`, x ? 'bad' : 'ok'])) }), A.vars({ best: b })); }); A.step(`At least ${b} crossed bricks.`, A.text('Result', b, 'ok'));
}
A.scenario('Six rows', 'width 6', () => run([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]));
""",
        ),
        dict(
            name='Most common edge position',
            idea='A line crosses every row except those with a brick edge at its position.',
            approach=r"""
**Count the edges.** Add up the widths in each row; every sum except the last is the position of an inner edge. Count each position in a map. The line at the most frequent position crosses `rows - count` bricks.

* Time: **O(b)** — `b` is the number of bricks.
* Space: **O(b)** — the different edge positions.
""",
            code=r"""
class BrickWall {
public:
    int leastBricks(const std::vector<std::vector<int>>& wall) {
        MyHashMap<int, int> edges;
        int most = 0;
        for (const std::vector<int>& row : wall) {
            int at = 0;
            for (int i = 0; i < std::ssize(row) - 1; ++i) {
                at += row[i];
                most = std::max(most, ++edges[at]);
            }
        }
        return std::ssize(wall) - most;
    }
};
""",
            trace=r"""
function run(W) {
  const w = W[0].reduce((a, b) => a + b), G = W.map(r => r.flatMap(x => [...Array(x).keys()].map(i => (i ? '' : x)))), C = W.map(r => r.flatMap((x, i) => new Array(x).fill(i % 2 ? 'alt' : 'sel'))), e = {}; const hl = Object.fromEntries(C.flatMap((r, i) => r.map((c, j) => [`${i},${j}`, c]))); A.step('Colours show the bricks; a number is the width.', A.grid('wall', G, { hl })); let m = 0; W.forEach((r, i) => { let p = 0; const q = []; r.slice(0, -1).forEach(x => { p += x; q.push(p); e[p] = (e[p] || 0) + 1; m = Math.max(m, e[p]); }); A.step(`Row ${i}: ${q.length ? `edges at ${q.join(', ')}` : 'no inner edge'}.`, A.grid('wall', G, { hl: { ...hl, ...Object.fromEntries(q.map(x => [`${i},${x}`, 'cur'])) } }), A.map('edges by position', e)); }); const b = Object.keys(e).find(k => e[k] === m); A.step(m ? `Position ${b} has ${m} edges.` : 'There is no inner edge at all.', A.map('edges by position', e, { hl: b })); A.step(`${W.length} − ${m} = ${W.length - m} crossed bricks.`, A.text('Result', W.length - m, 'ok'));
}
A.scenario('Six rows', 'width 6', () => run([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]));
A.scenario('Single bricks', 'width 2', () => run([[2], [2], [2]]));
""",
        ),
    ],
)
