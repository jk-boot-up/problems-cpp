"""1716. Calculate Money in Leetcode Bank"""

PROBLEM = dict(
    num=1716,
    slug='calculate-money-in-leetcode-bank',
    title='Calculate Money in Leetcode Bank',
    diff='Easy',
    topic='Math',
    spec=r"""
On the first Monday, 1 dollar is saved. Each day until Sunday, it is 1 dollar more than the day before; each Monday, 1 dollar more than the last Monday. Return the total after `n` days.

**Example**
```
n = 4  → 10   (1 + 2 + 3 + 4)
n = 10 → 37   (28 + 2 + 3 + 4)
n = 20 → 96
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static LeetcodeBank solution;

TEST(examples) {
    expectEqual(10, solution.totalMoney(4));
    expectEqual(37, solution.totalMoney(10));
    expectEqual(96, solution.totalMoney(20));
    expectEqual(28, solution.totalMoney(7));
}
""",
    versions=[
        dict(
            name='Day by day',
            idea='Add the amount of each day.',
            approach=r"""
**Simulation.** Day `i` (counted from 0) brings `i / 7 + i % 7 + 1` dollars.

* Time: **O(n)** — one step per day.
* Space: **O(1)**
""",
            code=r"""
class LeetcodeBank {
public:
    int totalMoney(int n) {
        int total = 0;
        for (int day = 0; day < n; ++day) total += day / 7 + day % 7 + 1;
        return total;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let t = 0; const N = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], D = []; A.step('Add the amount of each day.', A.vars({ total: 0 })); for (let i = 0; i < n; i++) { const x = Math.floor(i / 7) + i % 7 + 1; t += x; D.push(x); A.step(`${N[i % 7]} of week ${Math.floor(i / 7) + 1}: ${x}.`, A.arr('dollars', D, { hl: { [i]: 'cur' } }), A.vars({ total: t })); } A.step(`${t} dollars.`, A.text('Result', t, 'ok'));
}
A.scenario('One week and three days', 'n = 10', () => run(10));
""",
        ),
        dict(
            name='Sums of weeks and days',
            idea='Full weeks form an arithmetic sequence, and so do the remaining days.',
            approach=r"""
**Two formulas.** The first week gives 28, each further week 7 more: `w` weeks give `28w + 7 · w(w-1)/2`. The remaining `d` days begin with `w + 1` and give `d(w+1) + d(d-1)/2`.

* Time: **O(1)** — two arithmetic series with direct formulas.
* Space: **O(1)**
""",
            code=r"""
class LeetcodeBank {
public:
    int totalMoney(int n) {
        int w = n / 7, d = n % 7;
        return 28 * w + 7 * w * (w - 1) / 2 + d * (w + 1) + d * (d - 1) / 2;
    }
};
""",
            trace=r"""
function run(n) {
  const w = Math.floor(n / 7), d = n % 7, G = [...Array(Math.ceil(n / 7)).keys()].map(r => [...Array(7).keys()].map(c => (7 * r + c < n ? r + c + 1 : ''))), H = (a, b, k) => Object.fromEntries([...Array(b - a).keys()].map(i => [`${Math.floor((a + i) / 7)},${(a + i) % 7}`, k])); A.step('One row per week, from Monday to Sunday.', A.grid('dollars', G)); A.step(`${w} full week${w === 1 ? '' : 's'} and ${d} more day${d === 1 ? '' : 's'}.`, A.grid('dollars', G, { hl: { ...H(0, 7 * w, 'ok'), ...H(7 * w, n, 'alt') } })); const a = 28 * w + 7 * w * (w - 1) / 2, b = d * (w + 1) + d * (d - 1) / 2; A.step(`Full weeks: 28 · ${w} + 7 · ${w * (w - 1) / 2} = ${a}.`, A.arr('week sums', [...Array(w).keys()].map(i => 28 + 7 * i)), A.vars({ weeks: a })); A.step(`Remaining days: ${d} · ${w + 1} + ${d * (d - 1) / 2} = ${b}.`, A.arr('days', [...Array(d).keys()].map(i => w + 1 + i)), A.vars({ weeks: a, days: b })); A.step(`${a} + ${b} = ${a + b}.`, A.text('Result', a + b, 'ok'));
}
A.scenario('Two weeks and six days', 'n = 20', () => run(20));
A.scenario('One week and three days', 'n = 10', () => run(10));
""",
        ),
    ],
)
