"""1886. Determine Whether Matrix Can Be Obtained By Rotation"""

PROBLEM = dict(
    num=1886,
    slug='determine-whether-matrix-can-be-obtained-by-rotation',
    title='Determine Whether Matrix Can Be Obtained By Rotation',
    diff='Easy',
    topic='Matrix',
    spec=r"""
Return whether the binary matrix `mat` becomes equal to `target` by rotating it by 0, 90, 180 or 270 degrees.

**Example**
```
[[0,1],[1,0]], [[1,0],[0,1]] → true
[[0,1],[1,1]], [[1,0],[0,1]] → false
```

**Constraints**
* `1 <= n <= 10`
""",
    test=r"""
static MatrixRotation solution;

TEST(examples) {
    expectTrue(solution.findRotation({{0, 1}, {1, 0}}, {{1, 0}, {0, 1}}));
    expectFalse(solution.findRotation({{0, 1}, {1, 1}}, {{1, 0}, {0, 1}}));
    expectTrue(solution.findRotation({{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}, {{1, 1, 1}, {0, 1, 0}, {0, 0, 0}}));
}
""",
    versions=[
        dict(
            name='Rotate and compare',
            idea='Build the rotated matrix up to three times.',
            approach=r"""
**Simulation.** Compare, then rotate by 90 degrees, four times in total.

* Time: **O(n²)** — four rounds over all cells.
* Space: **O(n²)** — the rotated copy.
""",
            code=r"""
class MatrixRotation {
public:
    bool findRotation(std::vector<std::vector<int>> mat, const std::vector<std::vector<int>>& target) {
        int n = std::ssize(mat);
        for (int turn = 0; turn < 4; ++turn) {
            if (mat == target) return true;
            std::vector<std::vector<int>> rotated(n, std::vector<int>(n));
            for (int r = 0; r < n; ++r)
                for (int c = 0; c < n; ++c) rotated[c][n - 1 - r] = mat[r][c];
            mat = std::move(rotated);
        }
        return false;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(M, T) {
  const n = M.length; A.step('Compare, then rotate by 90 degrees.', A.grid('mat', M), A.grid('target', T)); for (let t = 0; t < 4; t++) { const h = {}; let o = true; M.forEach((r, i) => r.forEach((x, j) => { const e = x === T[i][j]; o &&= e; h[`${i},${j}`] = e ? 'ok' : 'bad'; })); A.step(`After ${90 * t}°: ${o ? 'equal' : 'different'}.`, A.grid('rotated', M, { hl: h }), A.grid('target', T)); if (o) { A.step(`${t} turn${t === 1 ? '' : 's'} ${t === 1 ? 'was' : 'were'} necessary.`, A.vars({ turns: t })); A.step('Possible.', A.text('Result', true, 'ok')); return; } M = M.map((r, i) => r.map((_, j) => M[n - 1 - j][i])); } A.step('Not possible.', A.text('Result', false, 'bad'));
}
A.scenario('Half a turn', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[1, 1, 1], [0, 1, 0], [0, 0, 0]]));
A.scenario('Not possible', '2 × 2', () => run([[0, 1], [1, 1]], [[1, 0], [0, 1]]));
""",
        ),
        dict(
            name='Four comparisons at once',
            idea='Compute the target place of each cell for all four rotations in a single pass.',
            approach=r"""
**Index formulas.** Turning clockwise, the cell `(r, c)` goes to `(c, n-1-r)`, then to `(n-1-r, n-1-c)`, then to `(n-1-c, r)`. One flag per rotation stays true as long as no cell contradicts it.

* Time: **O(n²)** — four comparisons per cell.
* Space: **O(1)** — four flags.
""",
            code=r"""
class MatrixRotation {
public:
    bool findRotation(const std::vector<std::vector<int>>& mat, const std::vector<std::vector<int>>& target) {
        int last = std::ssize(mat) - 1;
        bool by0 = true, by90 = true, by180 = true, by270 = true;
        for (int r = 0; r <= last; ++r) {
            for (int c = 0; c <= last; ++c) {
                by0 &= mat[r][c] == target[r][c];
                by90 &= mat[r][c] == target[c][last - r];
                by180 &= mat[r][c] == target[last - r][last - c];
                by270 &= mat[r][c] == target[last - c][r];
            }
        }
        return by0 || by90 || by180 || by270;
    }
};
""",
            trace=r"""
function run(M, T) {
  const l = M.length - 1, O = [true, true, true, true], N = ['0°', '90°', '180°', '270°']; A.step('One flag for each rotation.', A.grid('mat', M), A.grid('target', T)); for (let r = 0; r <= l; r++) for (let c = 0; c <= l; c++) { const P = [[r, c], [c, l - r], [l - r, l - c], [l - c, r]], X = []; P.forEach(([y, x], i) => { if (O[i] && T[y][x] !== M[r][c]) { O[i] = false; X.push(N[i]); } }); A.step(`Cell (${r}, ${c}) is ${M[r][c]}: ${X.length ? `${X.join(' and ')} no longer possible` : 'no contradiction'}.`, A.grid('mat', M, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('target', T, { hl: Object.fromEntries(P.map(([y, x]) => [`${y},${x}`, T[y][x] === M[r][c] ? 'ok' : 'bad'])) }), A.vars(Object.fromEntries(N.map((n, i) => [n, O[i]])))); } const o = O.includes(true); A.step(o ? `Rotation by ${N[O.indexOf(true)]} fits.` : 'No rotation fits.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Half a turn', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[1, 1, 1], [0, 1, 0], [0, 0, 0]]));
A.scenario('Not possible', '2 × 2', () => run([[0, 1], [1, 1]], [[1, 0], [0, 1]]));
""",
        ),
    ],
)
