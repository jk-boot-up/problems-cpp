"""2768. Number of Black Blocks"""

PROBLEM = dict(
    num=2768,
    slug='number-of-black-blocks',
    title='Number of Black Blocks',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Some cells of an `m x n` grid are black. A block is a 2 × 2 square. Return an array of size 5 whose entry `i` is the number of blocks with exactly `i` black cells.

**Example**
```
m = 3, n = 3, [[0,0]]             → [3,1,0,0,0]
m = 3, n = 3, [[0,0],[1,1],[0,2]] → [0,2,2,0,0]
```

**Constraints**
* `2 <= m, n <= 10^5`, up to `10^4` black cells
""",
    test=r"""
static CountBlackBlocks solution;

TEST(examples) {
    expectEqual({3, 1, 0, 0, 0}, solution.countBlackBlocks(3, 3, {{0, 0}}));
    expectEqual({0, 2, 2, 0, 0}, solution.countBlackBlocks(3, 3, {{0, 0}, {1, 1}, {0, 2}}));
    expectEqual({0, 0, 0, 0, 1}, solution.countBlackBlocks(2, 2, {{0, 0}, {1, 1}, {0, 1}, {1, 0}}));
    expectEqual({12, 0, 0, 0, 0}, solution.countBlackBlocks(4, 5, {}));
}
""",
    versions=[
        dict(
            name='Look at every block',
            idea='Visit all top-left corners and count black cells in the square.',
            approach=r"""
**Direct count.** Put the black cells in a set, then test the four cells of each of the `(m - 1)(n - 1)` blocks. Only suitable for small grids.

* Time: **O(m · n)** — every block.
* Space: **O(c)** — the set of black cells.
""",
            code=r"""
class CountBlackBlocks {
public:
    std::vector<long long> countBlackBlocks(int m, int n, const std::vector<std::vector<int>>& coordinates) {
        MyHashSet<long long> black;
        for (const std::vector<int>& c : coordinates) black.insert(static_cast<long long>(c[0]) * n + c[1]);
        std::vector<long long> blocks(5);
        for (int x = 0; x < m - 1; ++x) {
            for (int y = 0; y < n - 1; ++y) {
                int count = 0;
                for (int k = 0; k < 4; ++k)
                    if (black.contains(static_cast<long long>(x + k / 2) * n + y + k % 2)) ++count;
                ++blocks[count];
            }
        }
        return blocks;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(m, n, C) {
  const G = Array.from({ length: m }, (_, r) => Array.from({ length: n }, (_, c) => C.some(p => p[0] === r && p[1] === c) ? '■' : '')), r = [0, 0, 0, 0, 0]; A.step('Visit every 2 × 2 block.', A.grid('grid', G)); for (let i = 0; i < m - 1; i++) for (let j = 0; j < n - 1; j++) { const q = [[i, j], [i, j + 1], [i + 1, j], [i + 1, j + 1]], k = q.filter(([a, b]) => G[a][b]).length; r[k]++; A.step(`Block at (${i}, ${j}): ${k} black.`, A.grid('grid', G, { hl: Object.fromEntries(q.map(p => [p, 'cur'])) }), A.arr('blocks with 0, 1, 2, 3, 4 black cells', r, { hl: { [k]: 'ok' } })); } A.step(`Answer: [${r}].`, A.arr('Result', r));
}
A.scenario('Three black cells', '3 × 3', () => run(3, 3, [[0, 0], [1, 1], [0, 2]]));
""",
        ),
        dict(
            name='Count only touched blocks',
            idea='Each black cell belongs to at most four blocks; all other blocks have none.',
            approach=r"""
**Sparse counting.** The grid is far too large to scan. Name a block by its top-left corner. A black cell `(x, y)` lies in the blocks with corners `(x-1..x, y-1..y)` that fit in the grid; add 1 for each in a map. Blocks that never appear have 0: `(m-1)(n-1)` minus the size of the map.

* Time: **O(c)** — `c` black cells, four updates each.
* Space: **O(c)** — the map.
""",
            code=r"""
class CountBlackBlocks {
public:
    std::vector<long long> countBlackBlocks(int m, int n, const std::vector<std::vector<int>>& coordinates) {
        MyHashMap<long long, int> black;
        for (const std::vector<int>& c : coordinates)
            for (int x = std::max(0, c[0] - 1); x <= std::min(c[0], m - 2); ++x)
                for (int y = std::max(0, c[1] - 1); y <= std::min(c[1], n - 2); ++y)
                    ++black[static_cast<long long>(x) * n + y];
        std::vector<long long> blocks(5);
        blocks[0] = (m - 1LL) * (n - 1) - std::ssize(black);
        for (int count : black.values()) ++blocks[count];
        return blocks;
    }
};
""",
            trace=r"""
function run(m, n, C) {
  const G = Array.from({ length: m }, (_, r) => Array.from({ length: n }, (_, c) => C.some(p => p[0] === r && p[1] === c) ? '■' : '')), M = {}; A.step(`There are ${(m - 1) * (n - 1)} blocks. Look only at those that contain a black cell.`, A.grid('grid', G));
  for (const [x, y] of C) { const t = []; for (let i = Math.max(0, x - 1); i <= Math.min(x, m - 2); i++) for (let j = Math.max(0, y - 1); j <= Math.min(y, n - 2); j++) { M[`${i},${j}`] = (M[`${i},${j}`] || 0) + 1; t.push(`${i},${j}`); } A.step(`Cell (${x}, ${y}) is in ${t.length} block${t.length > 1 ? 's' : ''}, with corner${t.length > 1 ? 's' : ''} ${t.map(k => `(${k})`).join(', ')}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(t.map(k => [k, 'sel'])), [`${x},${y}`]: 'cur' } }), A.map('black cells per block', M)); }
  const r = [(m - 1) * (n - 1) - Object.keys(M).length, 0, 0, 0, 0]; Object.values(M).forEach(v => r[v]++); A.step(`${r[0]} block${r[0] === 1 ? ' was' : 's were'} never touched. Count the others by value.`, A.arr('blocks with 0, 1, 2, 3, 4 black cells', r)); A.step(`Answer: [${r}].`, A.arr('Result', r));
}
A.scenario('Three black cells', '3 × 3', () => run(3, 3, [[0, 0], [1, 1], [0, 2]]));
A.scenario('Neighbours', '3 × 4', () => run(3, 4, [[1, 1], [1, 2], [2, 2]]));
""",
        ),
    ],
)
