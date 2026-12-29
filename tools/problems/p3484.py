"""3484. Design Spreadsheet"""

PROBLEM = dict(
    num=3484,
    slug='design-spreadsheet',
    title='Design Spreadsheet',
    diff='Medium',
    topic='Design',
    spec=r"""
A sheet has columns `A` to `Z` and rows `1` to `rows`. `setCell("B2", v)` stores a value, `resetCell("B2")` sets it to 0, and `getValue("=X+Y")` returns the sum of two operands, each a cell or a non-negative number.

**Example**
```
getValue("=5+7") → 12
setCell("A1", 10), getValue("=A1+6") → 16
setCell("B2", 15), getValue("=A1+B2") → 25
resetCell("A1"), getValue("=A1+B2") → 15
```

**Constraints**
* `1 <= rows <= 1000`, up to `10^4` calls
""",
    test=r"""
TEST(examples) {
    Spreadsheet s(3);
    expectEqual(12, s.getValue("=5+7"));
    s.setCell("A1", 10);
    expectEqual(16, s.getValue("=A1+6"));
    s.setCell("B2", 15);
    expectEqual(25, s.getValue("=A1+B2"));
    s.resetCell("A1");
    expectEqual(15, s.getValue("=A1+B2"));
    expectEqual(0, s.getValue("=C3+Z1"));
}
""",
    versions=[
        dict(
            name='Two-dimensional array',
            idea='Reserve all cells and compute the position from the name.',
            approach=r"""
**Direct access.** The letter gives the column, the number the row. No hashing is needed, but all `26 · rows` cells take memory at once.

* Time: **O(1)** — per call; creating the sheet takes O(26 · rows).
* Space: **O(26 · rows)** — the whole sheet.
""",
            code=r"""
class Spreadsheet {
    std::vector<std::vector<int>> sheet;

public:
    explicit Spreadsheet(int rows) { sheet = std::vector<std::vector<int>>(rows + 1, std::vector<int>(26)); }

    void setCell(const std::string& cell, int value) { sheet[std::stoi(cell.substr(1))][cell[0] - 'A'] = value; }

    void resetCell(const std::string& cell) { setCell(cell, 0); }

    int getValue(const std::string& formula) {
        int sum = 0;
        for (const std::string& s : split(formula.substr(1), '+'))
            sum += std::isalpha(s[0]) ? sheet[std::stoi(s.substr(1))][s[0] - 'A'] : std::stoi(s);
        return sum;
    }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(O) {
  const G = [...Array(3)].map(() => [0, 0, 0, 0]), P = x => [+x.slice(1) - 1, x.charCodeAt(0) - 65]; const V = h => A.grid('sheet (columns A to D, rows 1 to 3)', G, { hl: h }); A.step('All cells start with 0.', V({})); for (const [o, x, v] of O) { if (o !== 'get') { const [r, c] = P(x); G[r][c] = v || 0; A.step(o === 'set' ? `setCell(${x}, ${v}).` : `resetCell(${x}).`, V({ [`${r},${c}`]: 'cur' })); } else { const h = {}, q = x.slice(1).split('+').map(y => { if (!/[A-Z]/.test(y[0])) return +y; const [r, c] = P(y); h[`${r},${c}`] = 'ok'; return G[r][c]; }); A.step(`getValue("${x}") = ${q[0]} + ${q[1]} = ${q[0] + q[1]}.`, V(h), A.text('Result', q[0] + q[1], 'ok')); } }
}
A.scenario('Numbers and cells', '7 calls', () => run([['get', '=5+7'], ['set', 'A1', 10], ['get', '=A1+6'], ['set', 'B2', 15], ['get', '=A1+B2'], ['reset', 'A1'], ['get', '=A1+B2']]));
""",
        ),
        dict(
            name='Map of set cells',
            idea='Only cells with a value are stored; missing ones count as 0.',
            approach=r"""
**Hash map by name.** The cell name is the key. For a formula, split at `+` and evaluate both operands: a capital letter at the start means a cell, otherwise parse the number.

* Time: **O(1)** — per call; the names and numbers are short.
* Space: **O(c)** — `c` cells that have been set.
""",
            code=r"""
class Spreadsheet {
    MyHashMap<std::string, int> cells;

public:
    explicit Spreadsheet(int /* rows */) {}

    void setCell(const std::string& cell, int value) { cells[cell] = value; }

    void resetCell(const std::string& cell) { cells.erase(cell); }

    int getValue(const std::string& formula) {
        std::size_t plus = formula.find('+');
        return operand(formula.substr(1, plus - 1)) + operand(formula.substr(plus + 1));
    }

private:
    int operand(const std::string& s) { return std::isalpha(s[0]) ? cells.getOrDefault(s, 0) : std::stoi(s); }
};
""",
            trace=r"""
function run(O) {
  const c = {}; A.step('No cell is set.', A.map('cells', c)); for (const [o, x, v] of O) { if (o === 'set') { c[x] = v; A.step(`setCell(${x}, ${v}).`, A.map('cells', c, { hl: x })); } else if (o === 'reset') { delete c[x]; A.step(`resetCell(${x}): remove it.`, A.map('cells', c)); } else { const p = x.slice(1).split('+'), q = p.map(y => (/[A-Z]/.test(y[0]) ? c[y] || 0 : +y)); A.step(`getValue("${x}"): ${p.map((y, i) => (y === String(q[i]) ? `${y} is a number` : `${y} is ${q[i]}`)).join(', ')}. Sum ${q[0] + q[1]}.`, A.map('cells', c, { hl: p.find(y => c[y] !== undefined) }), A.text('Result', q[0] + q[1], 'ok')); } }
}
A.scenario('Numbers and cells', '8 calls', () => run([['get', '=5+7'], ['set', 'A1', 10], ['get', '=A1+6'], ['set', 'B2', 15], ['get', '=A1+B2'], ['reset', 'A1'], ['get', '=A1+B2']]));
A.scenario('Cells that were never set', '4 calls', () => run([['get', '=C3+4'], ['set', 'C3', 9], ['get', '=C3+C3'], ['get', '=D1+C3']]));
""",
        ),
    ],
)
