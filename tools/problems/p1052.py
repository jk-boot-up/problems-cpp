"""1052. Grumpy Bookstore Owner"""

PROBLEM = dict(
    num=1052,
    slug='grumpy-bookstore-owner',
    title='Grumpy Bookstore Owner',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
In minute `i`, `customers[i]` people visit. They are unsatisfied if `grumpy[i] == 1`. Once, the owner can stay calm for `minutes` consecutive minutes. Return the largest number of satisfied customers.

**Example**
```
customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3 → 16
customers = [1], grumpy = [0], minutes = 1                             → 1
```

**Constraints**
* `1 <= minutes <= n <= 2 * 10^4`
""",
    test=r"""
static GrumpyBookstoreOwner solution;

TEST(examples) {
    expectEqual(16, solution.maxSatisfied({1, 0, 1, 2, 1, 1, 7, 5}, {0, 1, 0, 1, 0, 1, 0, 1}, 3));
    expectEqual(1, solution.maxSatisfied({1}, {0}, 1));
    expectEqual(9, solution.maxSatisfied({4, 5}, {1, 1}, 2));
    expectEqual(5, solution.maxSatisfied({4, 5}, {1, 1}, 1));
}
""",
    versions=[
        dict(
            name='Try every window',
            idea='Count the satisfied customers for every start of the calm period.',
            approach=r"""
**Brute force.** For each start, a customer counts if the minute is calm or lies in the window.

* Time: **O(n²)** — `n` starts, `n` minutes each.
* Space: **O(1)**
""",
            code=r"""
class GrumpyBookstoreOwner {
public:
    int maxSatisfied(const std::vector<int>& customers, const std::vector<int>& grumpy, int minutes) {
        int best = 0;
        for (int from = 0; from + minutes <= std::ssize(customers); ++from) {
            int sum = 0;
            for (int i = 0; i < std::ssize(customers); ++i)
                if (grumpy[i] == 0 || (i >= from && i < from + minutes)) sum += customers[i];
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(c, g, m) {
  let b = 0; A.step('Try every start of the calm period.', A.arr('customers', c), A.arr('grumpy', g)); for (let f = 0; f + m <= c.length; f++) { const ok = c.map((_, i) => !g[i] || (i >= f && i < f + m)), s = c.reduce((t, x, i) => t + (ok[i] ? x : 0), 0); b = Math.max(b, s); A.step(`Calm in minutes ${f} to ${f + m - 1}: ${s} satisfied.`, A.arr('customers', c, { range: [f, f + m - 1], hl: Object.fromEntries(ok.map((o, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ best: b })); } A.step(`Best: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Save the last minutes', '3 minutes', () => run([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3));
""",
        ),
        dict(
            name='Slide over the lost customers',
            idea='Customers in calm minutes are always satisfied; the window should win back as many of the others as possible.',
            approach=r"""
**Separate the two groups.** Sum the customers of calm minutes. For grumpy minutes, slide a window of the given length and find the largest number of customers it can save.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class GrumpyBookstoreOwner {
public:
    int maxSatisfied(const std::vector<int>& customers, const std::vector<int>& grumpy, int minutes) {
        int calm = 0, saved = 0, best = 0;
        for (int i = 0; i < std::ssize(customers); ++i) {
            if (grumpy[i] == 0) calm += customers[i];
            else saved += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) saved -= customers[i - minutes];
            best = std::max(best, saved);
        }
        return calm + best;
    }
};
""",
            trace=r"""
function run(c, g, m) {
  let calm = 0, s = 0, b = 0; const hl = () => Object.fromEntries(g.map((x, i) => [i, x ? 'bad' : 'ok'])); A.step('Green minutes are calm, red ones grumpy.', A.arr('customers', c, { hl: hl() })); c.forEach((x, i) => { if (g[i]) s += x; else calm += x; if (i >= m && g[i - m]) s -= c[i - m]; b = Math.max(b, s); A.step(`Minute ${i}: ${g[i] ? `${x} could be saved` : `${x} satisfied anyway`}. The window saves ${s}.`, A.arr('customers', c, { hl: hl(), range: [Math.max(0, i - m + 1), i] }), A.vars({ calm, window: s, best: b })); }); A.step(`${calm} + ${b} = ${calm + b}.`, A.text('Result', calm + b, 'ok'));
}
A.scenario('Save the last minutes', '3 minutes', () => run([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3));
A.scenario('Best window in the middle', '2 minutes', () => run([2, 6, 5, 1, 3], [0, 1, 1, 0, 1], 2));
""",
        ),
    ],
)
