"""2352. Equal Row and Column Pairs"""

PROBLEM = dict(
    num=2352,
    slug='equal-row-and-column-pairs',
    title='Equal Row and Column Pairs',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
Given an `n × n` grid, return the number of pairs `(r, c)` such that row `r` and column `c` contain the same values in the same order.

**Example**
```
[[3,2,1],[1,7,6],[2,7,7]]                 → 1
[[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]] → 3
```

**Constraints**
* `1 <= n <= 200`
""",
    test=r"""
static EqualRowColumnPairs solution;

TEST(examples) {
    expectEqual(1, solution.equalPairs({{3, 2, 1}, {1, 7, 6}, {2, 7, 7}}));
    expectEqual(3, solution.equalPairs({{3, 1, 2, 2}, {1, 4, 4, 5}, {2, 4, 2, 2}, {2, 4, 2, 2}}));
}
""",
    versions=[
        dict(
            name='Compare each row with each column',
            idea='Go through all pairs and stop at the first difference.',
            approach=r"""
**Brute force.** Most pairs differ at the first number already, so this is faster in practice than the bound suggests.

* Time: **O(n³)** — `n²` pairs with up to `n` comparisons.
* Space: **O(1)**
""",
            code=r"""
class EqualRowColumnPairs {
public:
    int equalPairs(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), pairs = 0;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                int i = 0;
                while (i < n && grid[r][i] == grid[i][c]) ++i;
                if (i == n) ++pairs;
            }
        }
        return pairs;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(G) {
  const n = G.length; let p = 0; A.step('Compare every row with every column.', A.grid('grid', G)); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { let i = 0; while (i < n && G[r][i] === G[i][c]) i++; const o = i === n; if (o) p++; const H = {}; for (let k = 0; k < n; k++) { H[`${r},${k}`] = 'sel'; H[`${k},${c}`] = 'alt'; } if (o) Object.keys(H).forEach(k => (H[k] = 'ok')); else { H[`${r},${i}`] = 'bad'; H[`${i},${c}`] = 'bad'; } A.step(`Row ${r} and column ${c}: ${o ? 'equal' : `different at place ${i}`}.`, A.grid('grid', G, { hl: H }), A.vars({ pairs: p })); } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Three pairs', '4 × 4 grid', () => run([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]));
A.scenario('One pair', '3 × 3 grid', () => run([[3, 2, 1], [1, 7, 6], [2, 7, 7]]));
""",
        ),
        dict(
            name='Hash rows, look up columns',
            idea='Count each row (as a key) in a hash map, then look up every column.',
            approach=r"""
**Row keys.** A whole row, a `std::vector<int>`, is the key of a `MyHashMap` that counts the rows. For each column, build the same kind of key and add the
number of equal rows.

* Time: **O(n²)** — every cell is read twice; hashing a key costs O(n), n times per side.
* Space: **O(n²)** — the stored row keys.
""",
            code=r"""
class EqualRowColumnPairs {
public:
    int equalPairs(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), pairs = 0;
        MyHashMap<std::vector<int>, int> rows;
        for (const std::vector<int>& row : grid) {
            ++rows[row];
        }
        for (int c = 0; c < n; ++c) {
            std::vector<int> key;
            for (int r = 0; r < n; ++r) key.push_back(grid[r][c]);
            pairs += rows.getOrDefault(key, 0);
        }
        return pairs;
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, rows = new Map(); g.forEach(r => rows.set(r.join(','), (rows.get(r.join(',')) || 0) + 1));
  A.step('Count every row in a hash map, using the row itself as the key.', A.grid('grid', g), A.hashTable('row → count', rows));
  let pairs = 0;
  for (let c = 0; c < n; c++) {
    const key = g.map(r => r[c]).join(','), hit = rows.get(key) || 0; pairs += hit;
    A.step(`Column ${c} reads [${key}]: it matches ${hit} row${hit === 1 ? '' : 's'}.`, A.grid('grid', g, { hl: Object.fromEntries(g.flatMap((r, i) => r.map((_, j) => [`${i},${j}`, j === c ? 'cur' : r.join(',') === key ? 'ok' : '']))) }), A.hashTable('row → count', rows, { hl: key }), A.vars({ pairs }));
  }
  A.step(`${pairs} equal row/column pairs.`, A.text('Result', pairs, 'ok'));
}
A.scenario('Three pairs', '4 × 4 grid', () => run([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]));
""",
        ),
    ],
)
