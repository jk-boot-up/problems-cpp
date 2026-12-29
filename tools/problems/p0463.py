"""463. Island Perimeter"""

PROBLEM = dict(
    num=463,
    slug='island-perimeter',
    title='Island Perimeter',
    diff='Easy',
    topic='Matrix',
    spec=r"""
A grid of `1` (land) and `0` (water) contains exactly one island with no lakes. Return the island's perimeter.

**Example**
```
0 1 0 0
1 1 1 0    → 16
0 1 0 0
1 1 0 0
```

**Constraints**
* `1 <= rows, cols <= 100`
""",
    test=r"""
static IslandPerimeter solution;

TEST(examples) {
    expectEqual(16, solution.islandPerimeter({{0, 1, 0, 0}, {1, 1, 1, 0}, {0, 1, 0, 0}, {1, 1, 0, 0}}));
    expectEqual(4, solution.islandPerimeter({{1}}));
    expectEqual(4, solution.islandPerimeter({{1, 0}}));
    expectEqual(8, solution.islandPerimeter({{1, 1}, {1, 1}}));
}
""",
    versions=[
        dict(
            name='Look at all four sides',
            idea='Count each side of a land cell that borders on water or the edge.',
            approach=r"""
**Direct counting.** For every land cell, test its four neighbours. A side belongs to the perimeter if there is no land behind it.

* Time: **O(m · n)** — four tests per cell.
* Space: **O(1)**
""",
            code=r"""
class IslandPerimeter {
public:
    int islandPerimeter(const std::vector<std::vector<int>>& grid) {
        int perimeter = 0;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] == 0) continue;
                perimeter +=
                    water(grid, r - 1, c) + water(grid, r + 1, c) + water(grid, r, c - 1) + water(grid, r, c + 1);
            }
        }
        return perimeter;
    }

private:
    int water(const std::vector<std::vector<int>>& grid, int r, int c) {
        return r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] == 0 ? 1 : 0;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(G) {
  let p = 0; A.step('Test the four sides of each land cell.', A.grid('grid', G)); G.forEach((q, r) => q.forEach((x, c) => { if (!x) return; const W = [['top', r - 1, c], ['bottom', r + 1, c], ['left', r, c - 1], ['right', r, c + 1]].filter(([, a, b]) => !G[a]?.[b]); p += W.length; A.step(`(${r}, ${c}): ${W.length ? `open at ${W.map(w => w[0]).join(', ')}` : 'land on all sides'}, ${W.length} side${W.length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(W.filter(([, a, b]) => G[a]?.[b] === 0).map(([, a, b]) => [`${a},${b}`, 'alt'])), [`${r},${c}`]: 'cur' } }), A.vars({ perimeter: p })); })); A.step(`Perimeter ${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Island with seven cells', '4 × 4', () => run([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]));
""",
        ),
        dict(
            name='Count cells and shared edges',
            idea='Each land cell adds 4 edges; each pair of touching land cells hides 2 of them.',
            approach=r"""
**Edges.** Every land cell has 4 sides. Each shared side between two land cells is counted once by each and is not part of the
perimeter. Count land cells and neighbours above and to the left: `4 · land - 2 · shared`.

* Time: **O(mn)** — each cell looks at a fixed number of neighbours.
* Space: **O(1)**.
""",
            code=r"""
class IslandPerimeter {
public:
    int islandPerimeter(const std::vector<std::vector<int>>& grid) {
        int land = 0, shared = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] != 1) continue;
                ++land;
                if (r > 0 && grid[r - 1][c] == 1) ++shared;
                if (c > 0 && grid[r][c - 1] == 1) ++shared;
            }
        return 4 * land - 2 * shared;
    }
};
""",
            trace=r"""
function run(g) {
  let land = 0, shared = 0; const hl = {};
  A.step('Each land cell starts with 4 sides; every side shared with another land cell is not on the perimeter.', A.grid('grid', g));
  for (let r = 0; r < g.length; r++) for (let c = 0; c < g[0].length; c++) {
    if (g[r][c] !== 1) continue;
    land++; const up = r > 0 && g[r - 1][c] === 1, left = c > 0 && g[r][c - 1] === 1; shared += up + left; hl[`${r},${c}`] = 'ok';
    A.step(`Land at (${r},${c})${up || left ? `, touching land ${[up ? 'above' : '', left ? 'to the left' : ''].filter(Boolean).join(' and ')}` : ''}.`, A.grid('grid', g, { hl: { ...hl, [`${r},${c}`]: 'cur' } }), A.vars({ land, shared }));
  }
  A.step(`4 × ${land} − 2 × ${shared} = ${4 * land - 2 * shared}.`, A.text('Result', 4 * land - 2 * shared, 'ok'));
}
A.scenario('Example', '4 × 4 island', () => run([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]));
""",
        ),
    ],
)
