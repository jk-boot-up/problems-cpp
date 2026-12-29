"""3195. Find the Minimum Area to Cover All Ones I"""

PROBLEM = dict(
    num=3195,
    slug='find-the-minimum-area-to-cover-all-ones-i',
    title='Find the Minimum Area to Cover All Ones I',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Return the smallest area of a rectangle with horizontal and vertical sides that contains all ones of the binary grid. There is at least one 1.

**Example**
```
[[0,1,0],[1,0,1]] → 6
[[1,0],[0,0]]     → 1
```

**Constraints**
* up to `1000 × 1000` cells
""",
    test=r"""
static AreaCoveringOnes solution;

TEST(examples) {
    expectEqual(6, solution.minimumArea({{0, 1, 0}, {1, 0, 1}}));
    expectEqual(1, solution.minimumArea({{1, 0}, {0, 0}}));
    expectEqual(4, solution.minimumArea({{0, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}}));
}
""",
    versions=[
        dict(
            name='Remove empty border lines',
            idea='Shrink the grid from all four sides until each side touches a one.',
            approach=r"""
**From outside to inside.** Remove empty rows at the top and the bottom, then empty columns at the left and the right. With many ones near the border, only a few cells are read.

* Time: **O(m · n)** — each cell at most twice.
* Space: **O(1)**
""",
            code=r"""
class AreaCoveringOnes {
public:
    int minimumArea(const std::vector<std::vector<int>>& grid) {
        int top = 0, bottom = std::ssize(grid) - 1, left = 0, right = std::ssize(grid[0]) - 1;
        while (empty(grid, top, top, left, right)) ++top;
        while (empty(grid, bottom, bottom, left, right)) --bottom;
        while (empty(grid, top, bottom, left, left)) ++left;
        while (empty(grid, top, bottom, right, right)) --right;
        return (bottom - top + 1) * (right - left + 1);
    }

private:
    bool empty(const std::vector<std::vector<int>>& grid, int top, int bottom, int left, int right) {
        for (int r = top; r <= bottom; ++r)
            for (int c = left; c <= right; ++c)
                if (grid[r][c] == 1) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(G) {
  let t = 0, b = G.length - 1, l = 0, r = G[0].length - 1; const E = (a, c, d, e) => { for (let i = a; i <= c; i++) for (let j = d; j <= e; j++) if (G[i][j]) return false; return true; }, V = (x, c) => { const h = {}; for (let i = t; i <= b; i++) for (let j = l; j <= r; j++) h[`${i},${j}`] = 'sel'; for (let i = x[0]; i <= x[1]; i++) for (let j = x[2]; j <= x[3]; j++) h[`${i},${j}`] = c; return A.grid('grid', G, { hl: h }); }; A.step('Begin with the whole grid.', A.grid('grid', G)); const S = [['Top row', () => [t, t, l, r], () => t++], ['Bottom row', () => [b, b, l, r], () => b--], ['Left column', () => [t, b, l, l], () => l++], ['Right column', () => [t, b, r, r], () => r--]]; for (const [n, f, g] of S) for (;;) { const x = f(), e = E(...x); A.step(`${n}: ${e ? 'empty, remove it' : 'contains a one, stop'}.`, V(x, e ? 'bad' : 'ok')); if (!e) break; g(); } const a = (b - t + 1) * (r - l + 1); A.step(`${b - t + 1} rows · ${r - l + 1} columns = ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('Empty border', '4 × 5', () => run([[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 0, 0]]));
""",
        ),
        dict(
            name='Bounding box',
            idea='The rectangle is determined by the first and last row and column with a one.',
            approach=r"""
**Minimum and maximum.** Each side must reach the outermost one in its direction, and this is also enough. Update four borders at every 1.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)**
""",
            code=r"""
class AreaCoveringOnes {
public:
    int minimumArea(const std::vector<std::vector<int>>& grid) {
        int top = std::ssize(grid), bottom = -1, left = std::ssize(grid[0]), right = -1;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] == 0) continue;
                top = std::min(top, r);
                bottom = r;
                left = std::min(left, c);
                right = std::max(right, c);
            }
        }
        return (bottom - top + 1) * (right - left + 1);
    }
};
""",
            trace=r"""
function run(G) {
  let t = 99, b = -1, l = 99, r = -1; A.step('Go through all cells.', A.grid('grid', G)); G.forEach((q, i) => q.forEach((x, j) => { if (!x) return; t = Math.min(t, i); b = i; l = Math.min(l, j); r = Math.max(r, j); const h = {}; for (let a = t; a <= b; a++) for (let c = l; c <= r; c++) h[`${a},${c}`] = 'sel'; h[`${i},${j}`] = 'cur'; A.step(`A one in row ${i}, column ${j}.`, A.grid('grid', G, { hl: h }), A.vars({ rows: `${t} to ${b}`, columns: `${l} to ${r}` })); })); const a = (b - t + 1) * (r - l + 1); A.step(`${b - t + 1} rows · ${r - l + 1} columns = ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('Ones on three sides', '2 × 3', () => run([[0, 1, 0], [1, 0, 1]]));
A.scenario('Empty border', '4 × 5', () => run([[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 0, 0]]));
""",
        ),
    ],
)
