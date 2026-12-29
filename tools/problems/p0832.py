"""832. Flipping an Image"""

PROBLEM = dict(
    num=832,
    slug='flipping-an-image',
    title='Flipping an Image',
    diff='Easy',
    topic='Matrix',
    spec=r"""
Reverse each row of the binary matrix, then replace every 0 by 1 and every 1 by 0. Return the result.

**Example**
```
[[1,1,0],[1,0,1],[0,0,0]] → [[1,0,0],[0,1,0],[1,1,1]]
```

**Constraints**
* `1 <= n <= 20`
""",
    test=r"""
static FlipImage solution;

TEST(examples) {
    expectEqual({{1, 0, 0}, {0, 1, 0}, {1, 1, 1}}, solution.flipAndInvertImage({{1, 1, 0}, {1, 0, 1}, {0, 0, 0}}));
    expectEqual({{1, 1, 0, 0}, {0, 1, 1, 0}, {0, 0, 0, 1}, {1, 0, 1, 0}},
                solution.flipAndInvertImage({{1, 1, 0, 0}, {1, 0, 0, 1}, {0, 1, 1, 1}, {1, 0, 1, 0}}));
}
""",
    versions=[
        dict(
            name='New matrix',
            idea='Compute each cell of the result from the mirrored cell.',
            approach=r"""
**Formula.** `out[r][c] = 1 - image[r][n - 1 - c]`. The input stays unchanged.

* Time: **O(n²)** — each cell once.
* Space: **O(n²)** — the new matrix.
""",
            code=r"""
class FlipImage {
public:
    std::vector<std::vector<int>> flipAndInvertImage(const std::vector<std::vector<int>>& image) {
        int n = std::ssize(image);
        std::vector<std::vector<int>> out(n, std::vector<int>(n));
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) out[r][c] = 1 - image[r][n - 1 - c];
        return out;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(M) {
  const n = M.length, O = M.map(r => r.map(() => '')); A.step('Read the mirrored cell and invert it.', A.grid('image', M)); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { O[r][c] = 1 - M[r][n - 1 - c]; A.step(`Row ${r}, column ${c}: 1 − ${M[r][n - 1 - c]} = ${O[r][c]}.`, A.grid('image', M, { hl: { [`${r},${n - 1 - c}`]: 'cur' } }), A.grid('out', O, { hl: { [`${r},${c}`]: 'ok' } })); } A.step('Done.', A.grid('Result', O));
}
A.scenario('Odd size', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 0, 0]]));
""",
        ),
        dict(
            name='Swap and invert together',
            idea='Reversing a row and inverting it can be done in one step with two pointers.',
            approach=r"""
**Two pointers per row.** Take the values at both ends, write each one inverted to the other side and move inwards. `x ^ 1` inverts a bit. In the middle of an odd row, both pointers meet, and the value is simply inverted.

* Time: **O(n²)** — each cell once.
* Space: **O(1)** — in place.
""",
            code=r"""
class FlipImage {
public:
    std::vector<std::vector<int>> flipAndInvertImage(std::vector<std::vector<int>> image) {
        for (std::vector<int>& row : image) {
            for (int l = 0, r = std::ssize(row) - 1; l <= r; ++l, --r) {
                int left = row[l];
                row[l] = row[r] ^ 1;
                row[r] = left ^ 1;
            }
        }
        return image;
    }
};
""",
            trace=r"""
function run(M) {
  M = M.map(r => r.slice()); const D = {}; A.step('Two pointers per row.', A.grid('image', M)); M.forEach((R, i) => { for (let l = 0, r = R.length - 1; l <= r; l++, r--) { const a = R[l], b = R[r]; R[l] = b ^ 1; R[r] = a ^ 1; A.step(l === r ? `The middle ${a} becomes ${a ^ 1}.` : `${a} and ${b}: swap and invert to ${b ^ 1} and ${a ^ 1}.`, A.grid('image', M, { hl: { ...D, [`${i},${l}`]: 'cur', [`${i},${r}`]: 'cur' } })); D[`${i},${l}`] = D[`${i},${r}`] = 'ok'; } }); A.step('Done.', A.grid('Result', M));
}
A.scenario('Odd size', '3 × 3', () => run([[1, 1, 0], [1, 0, 1], [0, 0, 0]]));
A.scenario('Even size', '4 × 4', () => run([[1, 1, 0, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 0]]));
""",
        ),
    ],
)
