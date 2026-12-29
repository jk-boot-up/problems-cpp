"""6. Zigzag Conversion"""

PROBLEM = dict(
    num=6,
    slug='zigzag-conversion',
    title='Zigzag Conversion',
    diff='Medium',
    topic='Array / String',
    spec=r"""
Write the string `s` in a zigzag pattern on `numRows` rows (down the rows, then diagonally back up, and repeat), then read it
row by row. For `"PAYPALISHIRING"` with 3 rows:
```
P   A   H   N
A P L S I I G
Y   I   R
```
which reads `"PAHNAPLSIIGYIR"`.

**Example 1**
```
Input:  s = "PAYPALISHIRING", numRows = 4
Output: "PINALSIGYAHRPI"
```

**Example 2**
```
Input:  s = "A", numRows = 1
Output: "A"
```

**Constraints**
* `1 <= s.length <= 1000`, `1 <= numRows <= 1000`
""",
    test=r"""
static ZigzagConversion solution;

TEST(threeRows) { expectEqual("PAHNAPLSIIGYIR", solution.convert("PAYPALISHIRING", 3)); }

TEST(fourRows) { expectEqual("PINALSIGYAHRPI", solution.convert("PAYPALISHIRING", 4)); }

TEST(oneRow) { expectEqual("AB", solution.convert("AB", 1)); }
""",
    versions=[
        dict(
            name='Fill a real grid',
            idea='Write the zigzag into a table and read it row by row.',
            approach=r"""
**Draw the picture.** Go down one column, then diagonally up to the right, and again down. The table needs at most one column per character. Most of its cells stay empty, but all of them are read.

* Time: **O(n · r)** — all cells of the table; `r` is the number of rows.
* Space: **O(n · r)** — the table.
""",
            code=r"""
class ZigzagConversion {
public:
    std::string convert(const std::string& s, int numRows) {
        if (numRows == 1) return s;
        std::vector<std::string> grid(numRows, std::string(s.size(), '\0'));
        int r = 0, c = 0;
        bool down = true;
        for (char letter : s) {
            grid[r][c] = letter;
            if (r == numRows - 1) down = false;
            else if (r == 0) down = true;
            if (down) {
                ++r;
            } else {
                --r;
                ++c;
            }
        }
        std::string out;
        for (const std::string& row : grid)
            for (char letter : row)
                if (letter != 0) out += letter;
        return out;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(s, n) {
  let r = 0, c = 0, d = true; const P = []; for (const _ of s) { P.push([r, c]); if (r === n - 1) d = false; else if (!r) d = true; if (d) r++; else { r--; c++; } } const w = Math.max(...P.map(p => p[1])) + 1, G = [...Array(n)].map(() => new Array(w).fill('')); A.step(`A table with ${n} rows.`, A.chars('s', s), A.grid('table', G)); [...s].forEach((x, i) => { const [a, b] = P[i]; G[a][b] = x; A.step(`Write ${x} in row ${a}, column ${b}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid('table', G, { hl: { [`${a},${b}`]: 'ok' } })); }); let o = ''; G.forEach((q, i) => { o += q.join(''); A.step(`Read row ${i}: ${q.join('')}.`, A.grid('table', G, { hl: Object.fromEntries(q.flatMap((x, j) => (x ? [[`${i},${j}`, 'cur']] : []))) }), A.text('text', o)); }); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Three rows', 'PAYPALISHI', () => run('PAYPALISHI', 3));
A.scenario('Four rows', 'PAYPALISH', () => run('PAYPALISH', 4));
""",
        ),
        dict(
            name='Row simulation',
            idea='Deal characters onto rows, bouncing the row index down and up; then read the rows in order.',
            approach=r"""
**Simulate the rows.** Keep one `std::string` per row and a current row with a direction. Append each character to the
current row; flip direction at the top and bottom rows. Concatenate the rows. With one row, return `s`.

* Time: **O(n)** — each character is placed once and read once.
* Space: **O(n)** — the row builders hold every character.
""",
            code=r"""
class ZigzagConversion {
public:
    std::string convert(const std::string& s, int numRows) {
        if (numRows == 1 || numRows >= std::ssize(s)) {
            return s;
        }
        std::vector<std::string> rows(numRows);
        for (int i = 0; i < numRows; ++i) {
            rows[i] = std::string();
        }
        int row = 0, step = 1;
        for (char c : s) {
            rows[row] += c;
            if (row == 0) {
                step = 1;
            } else if (row == numRows - 1) {
                step = -1;
            }
            row += step;
        }
        std::string out;
        for (const std::string& r : rows) {
            out += r;
        }
        return out;
    }
};
""",
            trace=r"""
function run(s, R) {
  const cols = s.length, g = Array.from({ length: R }, () => new Array(cols).fill(''));
  let row = 0, step = 1;
  const rows = Array.from({ length: R }, () => '');
  A.step(`Write the letters down the ${R} rows, then diagonally back up, and repeat.`, A.grid('zigzag', g), A.chars('s', s));
  [...s].forEach((c, i) => {
    g[row][i] = c; rows[row] += c;
    A.step(`'${c}' goes on row ${row}. ${row === R - 1 ? 'This is the bottom row, so turn upwards.' : row === 0 && i > 0 ? 'This is the top row, so turn downwards.' : ''}`, A.grid('zigzag', g, { hl: { [row + ',' + i]: 'cur' } }), A.chars('s', s, { hl: { [i]: 'cur' } }));
    if (row === 0) step = 1; else if (row === R - 1) step = -1;
    row += step;
  });
  A.step('Now read each row from left to right and join them.', A.arr('rows', rows, { hl: rows.map((_, t) => [t, 'sel']) }));
  A.step(`Result: "${rows.join('')}".`, A.text('Result', rows.join(''), 'ok'));
}
A.scenario('3 rows', 's = "PAYPALISHI", numRows = 3', () => run('PAYPALISHI', 3));
A.scenario('4 rows', 's = "PAYPALISH", numRows = 4', () => run('PAYPALISH', 4));
""",
        ),
    ],
)
