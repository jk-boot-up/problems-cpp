"""1861. Rotating the Box"""

PROBLEM = dict(
    num=1861,
    slug='rotating-the-box',
    title='Rotating the Box',
    diff='Medium',
    topic='Matrix',
    spec=r"""
A box is a grid of stones `#`, fixed obstacles `*` and empty cells `.`. It is turned 90° clockwise and the stones fall until they hit an obstacle, another stone or the bottom. Return the new `n x m` grid.

**Example**
```
[["#",".","#"]]                      → [["."],["#"],["#"]]
[["#",".","*","."],["#","#","*","."]] → [["#","."],["#","#"],["*","*"],[".","."]]
```

**Constraints**
* `1 <= m, n <= 500`
""",
    test=r"""
static RotatingTheBox solution;

static void check(const std::string& expected, const std::vector<std::string>& rows) {
    std::vector<std::string> in(rows.size());
    for (int i = 0; i < std::ssize(rows); ++i) in[i] = rows[i];
    std::string got;
    for (const std::string& r : solution.rotateTheBox(in)) {
        got += r;
        got += '/';
    }
    expectEqual(expected + "/", got);
}

TEST(examples) {
    check("./#/#", {"#.#"});
    check("#./##/**/..", {"#.*.", "##*."});
    check(".##/.##/##*/#*./#.*/#..", {"##*.*.", "###*..", "###.#."});
}
""",
    versions=[
        dict(
            name='Rotate, then let stones fall',
            idea='Turn the grid first and simulate gravity cell by cell.',
            approach=r"""
**Two separate steps.** Copy every cell to its rotated place. Then go from the bottom row up and move each stone down while the cell below is empty.

* Time: **O(m · n²)** — a stone may fall through all n rows.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class RotatingTheBox {
public:
    std::vector<std::string> rotateTheBox(const std::vector<std::string>& boxGrid) {
        int m = std::ssize(boxGrid), n = std::ssize(boxGrid[0]);
        std::vector<std::string> out(n, std::string(m, '\0'));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c) out[c][m - 1 - r] = boxGrid[r][c];
        for (int r = n - 2; r >= 0; --r) {
            for (int c = 0; c < m; ++c) {
                for (int at = r; at + 1 < n && out[at][c] == '#' && out[at + 1][c] == '.'; ++at) {
                    out[at][c] = '.';
                    out[at + 1][c] = '#';
                }
            }
        }
        return out;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(B) {
  const m = B.length, n = B[0].length, O = Array.from({ length: n }, (_, c) => Array.from({ length: m }, (_, k) => B[m - 1 - k][c])); A.step('The box before the turn.', A.grid('box', B.map(r => [...r]))); A.step('Turn it without gravity.', A.grid('turned', O)); for (let r = n - 2; r >= 0; r--) for (let c = 0; c < m; c++) { if (O[r][c] !== '#') continue; let a = r; while (a + 1 < n && O[a + 1][c] === '.') a++; if (a > r) { O[r][c] = '.'; O[a][c] = '#'; } A.step(a > r ? `The stone in row ${r} falls ${a - r} row${a - r > 1 ? 's' : ''}.` : `The stone in row ${r} cannot fall.`, A.grid('turned', O, { hl: { [`${a},${c}`]: 'ok', ...(a > r ? { [`${r},${c}`]: 'sel' } : {}) } })); } A.step('Everything has settled.', A.grid('Result', O));
}
A.scenario('Obstacles in both rows', '2 × 4', () => run(['#.*.', '##*.']));
""",
        ),
        dict(
            name='Write each stone where it lands',
            idea='Go through every row from the right with a pointer to the next free place.',
            approach=r"""
**The right side becomes the bottom.** In the original row, stones fall to the right. Scan from the right with `free`, the next place a stone can land. A stone goes to `free` and `free` moves left; an obstacle sets `free` just to its left. Row `r`, column `c` ends up at row `c`, column `m - 1 - r`.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class RotatingTheBox {
public:
    std::vector<std::string> rotateTheBox(const std::vector<std::string>& boxGrid) {
        int m = std::ssize(boxGrid), n = std::ssize(boxGrid[0]);
        std::vector<std::string> out(n, std::string(m, '.'));
        for (int r = 0; r < m; ++r) {
            int free = n - 1;
            for (int c = n - 1; c >= 0; --c) {
                if (boxGrid[r][c] == '#') out[free--][m - 1 - r] = '#';
                if (boxGrid[r][c] == '*') {
                    out[c][m - 1 - r] = '*';
                    free = c - 1;
                }
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(B) {
  const m = B.length, n = B[0].length, O = Array.from({ length: n }, () => new Array(m).fill('.')); A.step('After the turn, the right side is at the bottom.', A.grid('box', B.map(r => [...r]))); B.forEach((R, r) => { let f = n - 1; for (let c = n - 1; c >= 0; c--) { if (R[c] === '.') continue; if (R[c] === '#') { O[f][m - 1 - r] = '#'; A.step(`Row ${r}: the stone in column ${c} ${f === c ? 'stays there' : `falls to column ${f}`}.`, A.grid('box', B.map(x => [...x]), { hl: { [`${r},${c}`]: 'cur' } }), A.grid('turned box', O, { hl: { [`${f},${m - 1 - r}`]: 'ok' } })); f--; } else { O[c][m - 1 - r] = '*'; f = c - 1; A.step(`Row ${r}: the obstacle in column ${c} stays; stones to its left stop before it.`, A.grid('box', B.map(x => [...x]), { hl: { [`${r},${c}`]: 'bad' } }), A.grid('turned box', O, { hl: { [`${c},${m - 1 - r}`]: 'bad' } })); } } });
  A.step('All stones have landed.', A.grid('Result', O));
}
A.scenario('Obstacles in both rows', '2 × 4', () => run(['#.*.', '##*.']));
A.scenario('Stones pile up', '1 × 5', () => run(['#.#..']));
""",
        ),
    ],
)
