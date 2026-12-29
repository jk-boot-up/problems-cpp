"""2303. Calculate Amount Paid in Taxes"""

PROBLEM = dict(
    num=2303,
    slug='calculate-amount-paid-in-taxes',
    title='Calculate Amount Paid in Taxes',
    diff='Easy',
    topic='Simulation',
    spec=r"""
`brackets[i] = [upper, percent]`, sorted by upper limit: the income above the previous limit and up to `upper` is taxed with `percent`. Return the tax for `income`.

**Example**
```
[[3,50],[7,10],[12,25]], income = 10 → 2.65   (1.5 + 0.4 + 0.75)
[[1,0],[4,25],[5,50]], income = 2    → 0.25
```

**Constraints**
* up to `100` brackets, `income <= 1000`
""",
    test=r"""
static CalculateTax solution;

TEST(examples) {
    expectNear(2.65, solution.calculateTax({{3, 50}, {7, 10}, {12, 25}}, 10), 1e-5);
    expectNear(0.25, solution.calculateTax({{1, 0}, {4, 25}, {5, 50}}, 2), 1e-5);
    expectNear(0.0, solution.calculateTax({{2, 50}}, 0), 1e-5);
}
""",
    versions=[
        dict(
            name='Changes of the rate',
            idea='At each limit, only the difference between the new and the old rate is added for everything above it.',
            approach=r"""
**Another view.** Tax the whole income with the first rate. At each limit, the income above it is taxed with the difference to the next rate, which may be negative. The sum is the same.

* Time: **O(b)** — `b` brackets.
* Space: **O(1)**
""",
            code=r"""
class CalculateTax {
public:
    double calculateTax(const std::vector<std::vector<int>>& brackets, int income) {
        int tax = 0, limit = 0, rate = 0;
        for (const std::vector<int>& b : brackets) {
            tax += std::max(0, income - limit) * (b[1] - rate);
            limit = b[0];
            rate = b[1];
        }
        return tax / 100.0;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(B, x) {
  let t = 0, l = 0, r = 0; const L = B.map((b, i) => `from ${i ? B[i - 1][0] : 0}: ${b[1]}%`); A.step(`Income ${x}. Look only at the changes of the rate.`, A.arr('rates', L, { noIdx: true })); B.forEach(([u, p], i) => { const a = Math.max(0, x - l), d = p - r; t += a * d; A.step(`Above ${l}, the rate changes by ${d > 0 ? '+' : ''}${d}%: ${a} × ${d}% = ${(a * d / 100).toFixed(2)}.`, A.arr('rates', L, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ tax: (t / 100).toFixed(2) })); l = u; r = p; }); A.step(`Tax ${(t / 100).toFixed(2)}.`, A.text('Result', (t / 100).toFixed(2), 'ok'));
}
A.scenario('Three brackets', 'income 10', () => run([[3, 50], [7, 10], [12, 25]], 10));
""",
        ),
        dict(
            name='Bracket by bracket',
            idea='Each bracket taxes only the part of the income between its limits.',
            approach=r"""
**One pass.** In each bracket, `min(upper, income) - lower` is taxed. Stop when the income is used up. Adding whole numbers of percent and dividing at the end avoids rounding errors.

* Time: **O(b)** — `b` brackets.
* Space: **O(1)**
""",
            code=r"""
class CalculateTax {
public:
    double calculateTax(const std::vector<std::vector<int>>& brackets, int income) {
        int tax = 0, lower = 0;
        for (const std::vector<int>& b : brackets) {
            if (income <= lower) break;
            tax += (std::min(b[0], income) - lower) * b[1];
            lower = b[0];
        }
        return tax / 100.0;
    }
};
""",
            trace=r"""
function run(B, x) {
  let t = 0, l = 0; const L = B.map((b, i) => `${i ? B[i - 1][0] : 0}–${b[0]}: ${b[1]}%`); A.step(`Income ${x}.`, A.arr('brackets', L, { noIdx: true })); for (let i = 0; i < B.length; i++) { const [u, p] = B[i]; if (x <= l) { A.step(`The income does not reach the bracket ${L[i]}.`, A.arr('brackets', L, { noIdx: true, hl: { [i]: 'bad' } })); break; } const a = Math.min(u, x) - l; t += a * p; A.step(`${a} at ${p}%: ${(a * p / 100).toFixed(2)}.`, A.arr('brackets', L, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ tax: (t / 100).toFixed(2) })); l = u; } A.step(`Tax ${(t / 100).toFixed(2)}.`, A.text('Result', (t / 100).toFixed(2), 'ok'));
}
A.scenario('Three brackets', 'income 10', () => run([[3, 50], [7, 10], [12, 25]], 10));
A.scenario('Small income', 'income 2', () => run([[1, 0], [4, 25], [5, 50]], 2));
""",
        ),
    ],
)
