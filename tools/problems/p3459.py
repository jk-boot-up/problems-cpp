"""3459. Length of Longest V-Shaped Diagonal Segment"""

PROBLEM = dict(
    num=3459,
    slug='length-of-longest-v-shaped-diagonal-segment',
    title='Length of Longest V-Shaped Diagonal Segment',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
A segment starts at a cell with 1 and continues diagonally with `2, 0, 2, 0, …`. It may turn once by 90 degrees clockwise to another diagonal direction. Return the length of the longest one, or 0.

**Example**
```
[[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],[1,0,2,2,2],[2,0,0,2,2]] → 5
[[1,2,2,2,2],[2,2,2,2,0],[2,0,0,0,0],[0,0,2,2,2],[2,0,0,2,0]] → 5
[[1]]                                                         → 1
```

**Constraints**
* `1 <= n, m <= 500`, values 0, 1 and 2
""",
    test=r"""
static VShapedDiagonal solution;

TEST(examples) {
    expectEqual(5, solution.lenOfVDiagonal(
                       {{2, 2, 1, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
    expectEqual(4, solution.lenOfVDiagonal(
                       {{2, 2, 2, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
    expectEqual(5, solution.lenOfVDiagonal(
                       {{1, 2, 2, 2, 2}, {2, 2, 2, 2, 0}, {2, 0, 0, 0, 0}, {0, 0, 2, 2, 2}, {2, 0, 0, 2, 0}}));
    expectEqual(1, solution.lenOfVDiagonal({{1}}));
    expectEqual(0, solution.lenOfVDiagonal({{2, 0}}));
}
""",
    versions=[
        dict(
            name='Try every turning point',
            idea='For each start and direction, turn after every possible number of steps and measure.',
            approach=r"""
**Two arms.** Walk along the first arm. At each of its cells, measure the second arm clockwise from there. The same arms are measured again for other starts.

* Time: **O(n · m · L²)** — `L` is the length of a diagonal: up to `L` turning points with arms up to `L`.
* Space: **O(1)**
""",
            code=r"""
class VShapedDiagonal {
    inline static const std::vector<int> DR = {1, 1, -1, -1};  // clockwise
    inline static const std::vector<int> DC = {1, -1, -1, 1};

public:
    int lenOfVDiagonal(const std::vector<std::vector<int>>& grid) {
        int best = 0;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] != 1) continue;
                best = std::max(best, 1);
                for (int d = 0; d < 4; ++d) {
                    int first = arm(grid, r, c, d, 2);
                    for (int k = 1; k <= first; ++k) {
                        int second = arm(grid, r + k * DR[d], c + k * DC[d], (d + 1) % 4, k % 2 == 1 ? 0 : 2);
                        best = std::max(best, 1 + std::max(first, k + second));
                    }
                }
            }
        }
        return best;
    }

private:
    int arm(const std::vector<std::vector<int>>& grid, int r, int c, int d, int expected) {
        for (int length = 0;; ++length, expected = 2 - expected) {
            r += DR[d];
            c += DC[d];
            if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] != expected)
                return length;
        }
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(G) {
  const R = [1, 1, -1, -1], C = [1, -1, -1, 1], W = ['down right', 'down left', 'up left', 'up right']; const arm = (r, c, d, x) => { const p = []; for (;;) { r += R[d]; c += C[d]; if (G[r]?.[c] !== x) return p; p.push([r, c]); x = 2 - x; } }; let b = 0; A.step('Measure both arms for every start.', A.grid('grid', G)); G.forEach((q, r) => q.forEach((v, c) => { if (v !== 1) return; b = Math.max(b, 1); for (let d = 0; d < 4; d++) { const f = arm(r, c, d, 2); if (!f.length) continue; for (let k = 1; k <= f.length; k++) { const s = arm(...f[k - 1], (d + 1) % 4, k % 2 ? 0 : 2), l = 1 + Math.max(f.length, k + s.length); b = Math.max(b, l); A.step(`From (${r}, ${c}) ${W[d]}, turn after ${k} step${k > 1 ? 's' : ''}: ${s.length} more cell${s.length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(f.map((x, i) => [x.join(), i < k ? 'ok' : 'sel'])), ...Object.fromEntries(s.map(x => [x.join(), 'alt'])), [`${r},${c}`]: 'cur' } }), A.vars({ best: b })); } } })); A.step(`Longest segment: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('With a turn', '5 × 5', () => run([[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]));
""",
        ),
        dict(
            name='Memoize position, direction and turn',
            idea='The rest of a segment depends only on the cell, the direction and whether the turn was used.',
            approach=r"""
**Eight states per cell.** Directions are numbered clockwise, so a turn is `d + 1`. From a cell, the next value is known: after 1 and 0 comes 2, after 2 comes 0. Go straight on, or turn once; store the best length for each state.

* Time: **O(n · m)** — eight states per cell, constant work each.
* Space: **O(n · m)** — the stored lengths.
""",
            code=r"""
class VShapedDiagonal {
    inline static const std::vector<int> DR = {1, 1, -1, -1};  // clockwise
    inline static const std::vector<int> DC = {1, -1, -1, 1};
    std::vector<std::vector<int>> grid;
    std::vector<std::vector<std::vector<int>>> memo;

public:
    int lenOfVDiagonal(const std::vector<std::vector<int>>& grid) {
        this->grid = grid;
        memo = std::vector<std::vector<std::vector<int>>>(
            grid.size(), std::vector<std::vector<int>>(grid[0].size(), std::vector<int>(8)));
        int best = 0;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid[0]); ++c)
                for (int d = 0; d < 4 && grid[r][c] == 1; ++d)
                    best = std::max(best, 1 + go(r + DR[d], c + DC[d], 2, d, false));
        return best;
    }

private:
    int go(int r, int c, int expected, int d, bool turned) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] != expected) return 0;
        int state = turned ? d + 4 : d;
        if (memo[r][c][state] > 0) return memo[r][c][state];
        int length = go(r + DR[d], c + DC[d], 2 - expected, d, turned);
        if (!turned) {
            int e = (d + 1) % 4;
            length = std::max(length, go(r + DR[e], c + DC[e], 2 - expected, e, true));
        }
        return memo[r][c][state] = 1 + length;
    }
};
""",
            trace=r"""
function run(G) {
  const R = [1, 1, -1, -1], C = [1, -1, -1, 1], W = ['down right', 'down left', 'up left', 'up right'], M = new Map(); const f = (r, c, x, d, t) => { if (G[r]?.[c] !== x) return []; const k = [r, c, d, t].join(); if (M.has(k)) return M.get(k); let b = f(r + R[d], c + C[d], 2 - x, d, t); if (!t) { const e = (d + 1) % 4, q = f(r + R[e], c + C[e], 2 - x, e, true); if (q.length > b.length) b = q; } const p = [[r, c], ...b]; M.set(k, p); return p; }; let B = []; A.step('Segments start at a 1.', A.grid('grid', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x === 1 ? [[`${i},${j}`, 'cur']] : [])))) })); G.forEach((q, r) => q.forEach((v, c) => { if (v !== 1) return; for (let d = 0; d < 4; d++) { const p = [[r, c], ...f(r + R[d], c + C[d], 2, d, false)]; const w = p.length > B.length; if (w) B = p; A.step(`From (${r}, ${c}) ${W[d]}: length ${p.length}${w ? ', the longest so far' : ''}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(p.map(x => [x.join(), w ? 'ok' : 'alt'])), [`${r},${c}`]: 'cur' } }), A.vars({ best: B.length, 'stored states': M.size })); } })); A.step(`Longest segment: ${B.length}.`, A.grid('grid', G, { hl: Object.fromEntries(B.map(x => [x.join(), 'ok'])) }), A.text('Result', B.length, B.length ? 'ok' : 'bad'));
}
A.scenario('With a turn', '5 × 5', () => run([[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]));
A.scenario('Straight line', '5 × 5', () => run([[1, 2, 2, 2, 2], [2, 2, 2, 2, 0], [2, 0, 0, 0, 0], [0, 0, 2, 2, 2], [2, 0, 0, 2, 0]]));
""",
        ),
    ],
)
