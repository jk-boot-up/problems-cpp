"""1878. Get Biggest Three Rhombus Sums in a Grid"""

PROBLEM = dict(
    num=1878,
    slug='get-biggest-three-rhombus-sums-in-a-grid',
    title='Get Biggest Three Rhombus Sums in a Grid',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
A rhombus is a square turned by 45 degrees with its corners in cells of the grid; its sum contains only the border. A single cell is a rhombus of size 0. Return the three largest different sums in descending order, or all if there are fewer.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [20,9,8]
[[7,7,7]]                 → [7]
```

**Constraints**
* up to `50 × 50` values
""",
    test=r"""
static BiggestRhombusSums solution;

TEST(examples) {
    expectEqual({228, 216, 211},
                solution.getBiggestThree(
                    {{3, 4, 5, 1, 3}, {3, 3, 4, 2, 3}, {20, 30, 200, 40, 10}, {1, 5, 5, 4, 1}, {4, 3, 2, 2, 5}}));
    expectEqual({20, 9, 8}, solution.getBiggestThree({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({7}, solution.getBiggestThree({{7, 7, 7}}));
}
""",
    versions=[
        dict(
            name='Walk around each rhombus',
            idea='Add up the border cell by cell.',
            approach=r"""
**Brute force.** Begin at the top corner and walk along the four sides.

* Time: **O(m · n · min(m, n)²)** — the border length grows with the size: a fourth power for a square grid.
* Space: **O(1)** — the three best sums.
""",
            code=r"""
class BiggestRhombusSums {
public:
    std::vector<int> getBiggestThree(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::set<int> best;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                for (int s = 0; s <= std::min({r, m - 1 - r, c, n - 1 - c}); ++s) {
                    int sum = s == 0 ? grid[r][c] : 0;
                    for (int i = 0; i < s; ++i) {
                        sum += grid[r - s + i][c + i] + grid[r + i][c + s - i];
                        sum += grid[r + s - i][c - i] + grid[r - i][c - s + i];
                    }
                    best.insert(sum);
                    if (best.size() > 3) best.erase(best.begin());
                }
            }
        }
        return {best.rbegin(), best.rend()};
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length; let B = [], w = 0; A.step('Test every center and size.', A.grid('grid', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) for (let s = 0; s <= Math.min(r, m - 1 - r, c, n - 1 - c); s++) { const K = s ? [] : [[r, c]]; for (let i = 0; i < s; i++) K.push([r - s + i, c + i], [r + i, c + s - i], [r + s - i, c - i], [r - i, c - s + i]); const x = K.reduce((t, [a, b]) => t + G[a][b], 0); w += K.length; B = [...new Set([...B, x])].sort((a, b) => b - a).slice(0, 3); A.step(`Center (${r}, ${c}), size ${s}: ${x}.`, A.grid('grid', G, { hl: Object.fromEntries(K.map(k => [k.join(), 'ok'])) }), A.arr('three largest', B), A.vars({ 'cells read': w })); } A.step('All rhombuses are tested.', A.arr('Result', B));
}
A.scenario('Nine cells', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
""",
        ),
        dict(
            name='Diagonal prefix sums',
            idea='With sums along both diagonal directions, each side of a rhombus takes one subtraction.',
            approach=r"""
**Two prefix tables.** `down[r][c]` adds the values along the diagonal to the lower right up to this cell, `up[r][c]` along the diagonal to the lower left. A rhombus with center `(r, c)` and size `s` has four sides; subtract the corners that are counted twice. A sorted set keeps the three largest different sums.

* Time: **O(m · n · min(m, n))** — constant work for each center and size.
* Space: **O(m · n)** — two tables.
""",
            code=r"""
class BiggestRhombusSums {
public:
    std::vector<int> getBiggestThree(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> down(m + 1, std::vector<int>(n + 2)), up(m + 1, std::vector<int>(n + 2));
        for (int r = 1; r <= m; ++r) {
            for (int c = 1; c <= n; ++c) {
                down[r][c] = down[r - 1][c - 1] + grid[r - 1][c - 1];
                up[r][c] = up[r - 1][c + 1] + grid[r - 1][c - 1];
            }
        }
        std::set<int> best;
        for (int r = 1; r <= m; ++r) {
            for (int c = 1; c <= n; ++c) {
                add(best, grid[r - 1][c - 1]);
                for (int s = 1; s < std::min({r, m - r + 1, c, n - c + 1}); ++s) {
                    int sum = down[r][c + s] - down[r - s][c]    // top to right, without the top
                              + down[r + s][c] - down[r][c - s]  // left to bottom, without the left
                              + up[r][c - s] - up[r - s][c]      // top to left, without the top
                              + up[r + s][c] - up[r][c + s]      // right to bottom, without the right
                              + grid[r - s - 1][c - 1] - grid[r + s - 1][c - 1];
                    add(best, sum);
                }
            }
        }
        return {best.rbegin(), best.rend()};
    }

private:
    void add(std::set<int>& best, int sum) {
        best.insert(sum);
        if (best.size() > 3) best.erase(best.begin());
    }
};
""",
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, g = (T, r, c) => T[r]?.[c] ?? 0, D = G.map(() => []), U = G.map(() => []); let B = []; for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { D[r][c] = g(D, r - 1, c - 1) + G[r][c]; } for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) U[r][c] = g(U, r - 1, c + 1) + G[r][c]; A.step('The grid.', A.grid('grid', G)); A.step('Sums along both diagonal directions, from the top.', A.grid('to the lower right', D), A.grid('to the lower left', U)); const add = x => { B = [...new Set([...B, x])].sort((a, b) => b - a).slice(0, 3); }; G.flat().forEach(add); A.step('All single cells are rhombuses.', A.arr('three largest', B)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) for (let s = 1; s <= Math.min(r, m - 1 - r, c, n - 1 - c); s++) { const h = {}; for (let i = 0; i < s; i++) { h[`${r - s + i},${c + i}`] = 'ok'; h[`${r + i},${c + s - i}`] = 'ok'; h[`${r + s - i},${c - i}`] = 'ok'; h[`${r - i},${c - s + i}`] = 'ok'; } const x = Object.keys(h).reduce((t, k) => { const [a, b] = k.split(','); return t + G[a][b]; }, 0); add(x); A.step(`Center (${r}, ${c}), size ${s}: sides ${g(D, r, c + s) - g(D, r - s - 1, c - 1)}, ${g(D, r + s, c) - g(D, r - 1, c - s - 1)}, ${g(U, r, c - s) - g(U, r - s - 1, c + 1)}, ${g(U, r + s, c) - g(U, r - 1, c + s + 1)} without double corners: ${x}.`, A.grid('grid', G, { hl: { ...h, [`${r},${c}`]: 'cur' } }), A.arr('three largest', B)); } A.step('All rhombuses are tested.', A.arr('Result', B));
}
A.scenario('Nine cells', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Two sizes', '5 × 5', () => run([[3, 4, 5, 1, 3], [3, 3, 4, 2, 3], [20, 30, 200, 40, 10], [1, 5, 5, 4, 1], [4, 3, 2, 2, 5]]));
""",
        ),
    ],
)
