"""1491. Average Salary Excluding the Minimum and Maximum Salary"""

PROBLEM = dict(
    num=1491,
    slug='average-salary-excluding-the-minimum-and-maximum-salary',
    title='Average Salary Excluding the Minimum and Maximum Salary',
    diff='Easy',
    topic='Array',
    spec=r"""
Given unique salaries, return the average excluding the minimum and the maximum salary.

**Example**
```
[4000,3000,1000,2000] → 2500.0
[1000,2000,3000]      → 2000.0
```

**Constraints**
* `3 <= salary.length <= 100`
""",
    test=r"""
static AverageSalary solution;

TEST(examples) {
    expectNear(2500.0, solution.average({4000, 3000, 1000, 2000}), 1e-9);
    expectNear(2000.0, solution.average({1000, 2000, 3000}), 1e-9);
    expectNear(3500.0, solution.average({6000, 5000, 4000, 3000, 2000, 1000}), 1e-9);
}
""",
    versions=[
        dict(
            name='Sort first',
            idea='After sorting, skip the first and the last salary.',
            approach=r"""
**Sorting.** The smallest and the largest value stand at the ends. The complete order is more than needed.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
""",
            code=r"""
class AverageSalary {
public:
    double average(std::vector<int> salary) {
        std::sort(salary.begin(), salary.end());
        double sum = 0;
        for (int i = 1; i < std::ssize(salary) - 1; ++i) sum += salary[i];
        return sum / (static_cast<int>(salary.size()) - 2);
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  A.step('The salaries.', A.arr('salary', a)); a = a.slice().sort((x, y) => x - y); const n = a.length, H = { 0: 'bad', [n - 1]: 'bad' }; A.step('Sort them. The two ends do not count.', A.arr('salary', a, { hl: H })); let s = 0; for (let i = 1; i < n - 1; i++) { s += a[i]; A.step(`Add ${a[i]}.`, A.arr('salary', a, { hl: { ...H, [i]: 'cur' } }), A.vars({ sum: s })); } A.step(`${s} / ${n - 2} = ${s / (n - 2)}.`, A.text('Result', s / (n - 2), 'ok'));
}
A.scenario('Four salaries', '[4000,3000,1000,2000]', () => run([4000, 3000, 1000, 2000]));
A.scenario('Three salaries', '[1000,2000,3000]', () => run([1000, 2000, 3000]));
""",
        ),
        dict(
            name='Single pass',
            idea='One pass for the sum, the minimum and the maximum.',
            approach=r"""
**Sum, min, max.** Add everything, then subtract the smallest and largest and divide by `n - 2`.

* Time: **O(n)** — one pass.
* Space: **O(1)**.
""",
            code=r"""
class AverageSalary {
public:
    double average(const std::vector<int>& salary) {
        long long sum = 0;
        int min = INT_MAX, max = INT_MIN;
        for (int s : salary) {
            sum += s;
            min = std::min(min, s);
            max = std::max(max, s);
        }
        return static_cast<double>(sum - min - max) / (static_cast<int>(salary.size()) - 2);
    }
};
""",
            trace=r"""
function run(s) {
  let sum = 0, min = Infinity, max = -Infinity;
  A.step('One pass: keep the sum, the smallest and the largest salary.', A.arr('salary', s));
  s.forEach((v, i) => { sum += v; min = Math.min(min, v); max = Math.max(max, v); A.step(`Add ${v}.`, A.arr('salary', s, { hl: { [i]: 'cur' } }), A.vars({ sum, min, max })); });
  const avg = (sum - min - max) / (s.length - 2);
  A.step(`(${sum} − ${min} − ${max}) / ${s.length - 2} = ${avg}.`, A.arr('salary', s, { hl: { [s.indexOf(min)]: 'bad', [s.indexOf(max)]: 'bad' } }), A.text('Result', avg, 'ok'));
}
A.scenario('Example', '[4000,3000,1000,2000]', () => run([4000, 3000, 1000, 2000]));
""",
        ),
    ],
)
