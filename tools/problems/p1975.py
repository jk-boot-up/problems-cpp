"""1975. Maximum Matrix Sum"""

PROBLEM = dict(
    num=1975,
    slug='maximum-matrix-sum',
    title='Maximum Matrix Sum',
    diff='Medium',
    topic='Matrix',
    spec=r"""
One operation multiplies two neighbouring numbers of the matrix by `-1`. Return the largest possible sum after any number of operations.

**Example**
```
[[1,-1],[-1,1]]              → 4
[[1,2,3],[-1,-2,-3],[1,2,3]] → 16
```

**Constraints**
* `2 <= n <= 250`, values from `-10^5` to `10^5`
""",
    test=r"""
static MaximumMatrixSum solution;

TEST(examples) {
    expectEqual(4LL, solution.maxMatrixSum({{1, -1}, {-1, 1}}));
    expectEqual(16LL, solution.maxMatrixSum({{1, 2, 3}, {-1, -2, -3}, {1, 2, 3}}));
    expectEqual(6LL, solution.maxMatrixSum({{-1, 0}, {2, 3}}));
}
""",
    versions=[
        dict(
            name='Best sums for both parities',
            idea='For each number, choose its sign and keep the best sum with an even and an odd count of changes.',
            approach=r"""
**DP with two states.** The operations can change exactly the sets of even size. So go through all numbers, keep or change each sign, and remember the best sum for an even and for an odd number of changes. The even one is the answer.

* Time: **O(n²)** — constant work per number.
* Space: **O(1)** — two values.
""",
            code=r"""
class MaximumMatrixSum {
public:
    long long maxMatrixSum(const std::vector<std::vector<int>>& matrix) {
        long long even = 0, odd = LLONG_MIN / 2;
        for (const std::vector<int>& row : matrix) {
            for (int x : row) {
                long long nextEven = std::max(even + x, odd - x);
                odd = std::max(odd + x, even - x);
                even = nextEven;
            }
        }
        return even;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M) {
  let e = 0, o = -Infinity; const f = x => (x === -Infinity ? '–' : x); A.step('No number yet: an odd count is impossible.', A.grid('matrix', M), A.vars({ even: 0, odd: '–' })); M.forEach((r, i) => r.forEach((x, j) => { const a = Math.max(e + x, o - x), b = Math.max(o + x, e - x), t = e + x >= o - x; A.step(`${x}: even count ${t ? `keeps it, ${f(e)} + (${x})` : `changes it, ${f(o)} − (${x})`} = ${a}.`, A.grid('matrix', M, { hl: { [`${i},${j}`]: 'cur' } }), A.vars({ even: a, odd: b })); e = a; o = b; })); A.step(`Best sum with an even count: ${e}.`, A.text('Result', e, 'ok'));
}
A.scenario('Odd count', '3 × 3', () => run([[1, 2, 3], [-1, -2, -3], [1, 2, 3]]));
""",
        ),
        dict(
            name='Parity of the negative numbers',
            idea='Minus signs can be moved anywhere and removed in pairs, so at most one remains.',
            approach=r"""
**Invariant.** A chain of operations changes the sign of any two numbers. So with an even count of negative numbers, all become positive. With an odd count, one minus sign remains; put it on the number with the smallest absolute value. This costs twice its value. A 0 takes the sign for free, and the formula covers this too.

* Time: **O(n²)** — each number once.
* Space: **O(1)**
""",
            code=r"""
class MaximumMatrixSum {
public:
    long long maxMatrixSum(const std::vector<std::vector<int>>& matrix) {
        long long sum = 0;
        int smallest = INT_MAX, negative = 0;
        for (const std::vector<int>& row : matrix) {
            for (int x : row) {
                sum += std::abs(x);
                smallest = std::min(smallest, std::abs(x));
                if (x < 0) ++negative;
            }
        }
        return negative % 2 == 0 ? sum : sum - 2LL * smallest;
    }
};
""",
            trace=r"""
function run(M) {
  let s = 0, m = Infinity, c = 0, y; const D = {}; A.step('Add up the absolute values and count the minus signs.', A.grid('matrix', M)); M.forEach((r, i) => r.forEach((x, j) => { const a = Math.abs(x); s += a; if (a < m) { m = a; y = `${i},${j}`; } if (x < 0) { c++; D[`${i},${j}`] = 'bad'; } A.step(`${x}: absolute value ${a}${x < 0 ? ', negative' : ''}.`, A.grid('matrix', M, { hl: { ...D, [`${i},${j}`]: 'cur' } }), A.vars({ sum: s, smallest: m, negative: c })); })); const o = c % 2, r = s - (o ? 2 * m : 0); A.step(o ? `${c} is odd: one minus sign remains, best on ${m}.` : `${c} is even: all signs disappear.`, A.grid('after the operations', M.map((q, i) => q.map((x, j) => (o && `${i},${j}` === y ? -Math.abs(x) + 0 : Math.abs(x)))), { hl: o ? { [y]: 'bad' } : {} })); A.step(o ? `${s} − 2 · ${m} = ${r}.` : `${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Odd count', '3 × 3', () => run([[1, 2, 3], [-1, -2, -3], [1, 2, 3]]));
A.scenario('Even count', '2 × 2', () => run([[1, -1], [-1, 1]]));
""",
        ),
    ],
)
