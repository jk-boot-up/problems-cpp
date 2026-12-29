"""2965. Find Missing and Repeated Values"""

PROBLEM = dict(
    num=2965,
    slug='find-missing-and-repeated-values',
    title='Find Missing and Repeated Values',
    diff='Easy',
    topic='Math',
    spec=r"""
An `n × n` grid contains the numbers `1 … n²`, but `a` occurs twice and `b` is missing. Return `[a, b]`.

**Example**
```
[[1,3],[2,2]]             → [2,4]
[[9,1,7],[8,9,2],[3,4,6]] → [9,5]
```

**Constraints**
* `2 <= n <= 50`
""",
    test=r"""
static MissingAndRepeated solution;

TEST(examples) {
    expectEqual({2, 4}, solution.findMissingAndRepeatedValues({{1, 3}, {2, 2}}));
    expectEqual({9, 5}, solution.findMissingAndRepeatedValues({{9, 1, 7}, {8, 9, 2}, {3, 4, 6}}));
    expectEqual({1, 4}, solution.findMissingAndRepeatedValues({{1, 1}, {2, 3}}));
}
""",
    versions=[
        dict(
            name='Count the numbers',
            idea='Mark each number; the one with count 2 is repeated, the one with 0 is missing.',
            approach=r"""
**Counters.** One counter for each number from 1 to n².

* Time: **O(n²)** — grid and counters.
* Space: **O(n²)** — the counters.
""",
            code=r"""
class MissingAndRepeated {
public:
    std::vector<int> findMissingAndRepeatedValues(const std::vector<std::vector<int>>& grid) {
        std::vector<int> count(grid.size() * grid.size() + 1);
        std::vector<int> out(2);
        for (const std::vector<int>& row : grid)
            for (int x : row) ++count[x];
        for (int x = 1; x < std::ssize(count); ++x) {
            if (count[x] == 2) out[0] = x;
            if (count[x] == 0) out[1] = x;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(G) {
  const n = G.length, c = new Array(n * n + 1).fill(0); c[0] = '–'; A.step('One counter for each number.', A.grid('grid', G), A.arr('count', c)); G.forEach((r, i) => { r.forEach(x => c[x]++); A.step(`Count row ${i}.`, A.grid('grid', G, { hl: Object.fromEntries(r.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('count', c, { hl: Object.fromEntries(r.map(x => [x, c[x] > 1 ? 'bad' : 'ok'])) })); }); const a = c.indexOf(2), b = c.indexOf(0); A.step(`${a} has the count 2 and ${b} the count 0.`, A.arr('count', c, { hl: { [a]: 'ok', [b]: 'bad' } })); A.step('Done.', A.arr('Result', [a, b]));
}
A.scenario('Larger grid', '3 × 3', () => run([[9, 1, 7], [8, 9, 2], [3, 4, 6]]));
""",
        ),
        dict(
            name='Sum and sum of squares',
            idea='Two equations give the two unknown numbers.',
            approach=r"""
**Differences.** Compared with the expected sums, the sum differs by `d = a - b` and the sum of squares by `q = a² - b² = (a - b)(a + b)`. So `a + b = q / d`, and both numbers follow.

* Time: **O(n²)** — one pass over the grid.
* Space: **O(1)**
""",
            code=r"""
class MissingAndRepeated {
public:
    std::vector<int> findMissingAndRepeatedValues(const std::vector<std::vector<int>>& grid) {
        long long d = 0, q = 0, expected = 1;
        for (const std::vector<int>& row : grid) {
            for (int x : row) {
                d += x - expected;
                q += static_cast<long long>(x) * x - expected * expected;
                ++expected;
            }
        }
        long long sum = q / d;
        return {static_cast<int>(sum + d) / 2, static_cast<int>(sum - d) / 2};
    }
};
""",
            trace=r"""
function run(G) {
  let d = 0, q = 0, e = 1; A.step('Compare the numbers with 1, 2, 3, …', A.grid('grid', G)); G.forEach((r, i) => { const f = e; r.forEach(x => { d += x - e; q += x * x - e * e; e++; }); A.step(`Row ${i}: subtract ${f} to ${e - 1} and their squares.`, A.grid('grid', G, { hl: Object.fromEntries(r.map((_, j) => [`${i},${j}`, 'cur'])) }), A.vars({ 'difference of sums': d, 'difference of squares': q })); }); A.step(`a − b = ${d} and (a − b)(a + b) = ${q}, so a + b = ${q / d}.`, A.vars({ 'a − b': d, 'a + b': q / d })); const a = (q / d + d) / 2, b = (q / d - d) / 2; A.step(`a = ${a} occurs twice, b = ${b} is missing.`, A.grid('grid', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.map((x, j) => [`${i},${j}`, x === a ? 'ok' : '']))) }), A.arr('Result', [a, b]));
}
A.scenario('Larger grid', '3 × 3', () => run([[9, 1, 7], [8, 9, 2], [3, 4, 6]]));
A.scenario('Small grid', '2 × 2', () => run([[1, 3], [2, 2]]));
""",
        ),
    ],
)
