"""1502. Can Make Arithmetic Progression From Sequence"""

PROBLEM = dict(
    num=1502,
    slug='can-make-arithmetic-progression-from-sequence',
    title='Can Make Arithmetic Progression From Sequence',
    diff='Easy',
    topic='Array',
    spec=r"""
Return whether the numbers can be reordered so that all neighbours have the same difference.

**Example**
```
[3,5,1] → true
[1,2,4] → false
```

**Constraints**
* `2 <= arr.length <= 1000`
""",
    test=r"""
static ArithmeticProgression solution;

TEST(examples) {
    expectTrue(solution.canMakeArithmeticProgression({3, 5, 1}));
    expectFalse(solution.canMakeArithmeticProgression({1, 2, 4}));
    expectTrue(solution.canMakeArithmeticProgression({7, 7, 7}));
    expectFalse(solution.canMakeArithmeticProgression({1, 3, 3, 7}));
    expectTrue(solution.canMakeArithmeticProgression({20, -10, 0, 10, -20}));
}
""",
    versions=[
        dict(
            name='Sort and compare',
            idea='In a progression, the sorted order has equal differences.',
            approach=r"""
**Direct solution.** Sort a copy and compare each difference with the first one.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class ArithmeticProgression {
public:
    bool canMakeArithmeticProgression(const std::vector<int>& arr) {
        std::vector<int> a = arr;
        std::sort(a.begin(), a.end());
        for (int i = 2; i < std::ssize(a); ++i)
            if (a[i] - a[i - 1] != a[1] - a[0]) return false;
        return true;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  A.step('The numbers in the given order.', A.arr('arr', a)); a = a.slice().sort((x, y) => x - y); const d = a[1] - a[0]; A.step(`Sort them. The first difference is ${d}.`, A.arr('sorted', a, { hl: { 0: 'ok', 1: 'ok' } })); for (let i = 2; i < a.length; i++) { const e = a[i] - a[i - 1], o = e === d; A.step(`${a[i]} − ${a[i - 1]} = ${e}${o ? '' : `, not ${d}`}.`, A.arr('sorted', a, { hl: { [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('No progression.', A.text('Result', false, 'bad')); return; } } A.step('All differences are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Possible', '[9,1,7,3,5]', () => run([9, 1, 7, 3, 5]));
A.scenario('Different steps', '[4,1,7,2]', () => run([4, 1, 7, 2]));
""",
        ),
        dict(
            name='Put each number at its place',
            idea='Minimum and maximum determine the step, and the step determines the index of every number.',
            approach=r"""
**Cyclic placement.** The step is `(max - min) / (n - 1)` and must be a whole number. The number `x` belongs to index `(x - min) / step`; the division must work out without a remainder. Swap numbers to their places; if an equal number is already there, a duplicate has been found.

* Time: **O(n)** — each swap puts one number at its final place.
* Space: **O(1)** — in place.
""",
            code=r"""
class ArithmeticProgression {
public:
    bool canMakeArithmeticProgression(std::vector<int> arr) {
        int n = std::ssize(arr), min = arr[0], max = arr[0];
        for (int x : arr) {
            min = std::min(min, x);
            max = std::max(max, x);
        }
        if (min == max) return true;
        if ((max - min) % (n - 1) != 0) return false;
        int step = (max - min) / (n - 1);
        for (int i = 0; i < n;) {
            if ((arr[i] - min) % step != 0) return false;
            int place = (arr[i] - min) / step;
            if (place == i) {
                ++i;
                continue;
            }
            if (arr[place] == arr[i]) return false;
            std::swap(arr[place], arr[i]);
        }
        return true;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice(); const n = a.length, m = Math.min(...a), M = Math.max(...a); A.step(`Smallest ${m}, largest ${M}.`, A.arr('arr', a)); if (m === M) { A.step('All are equal.', A.text('Result', true, 'ok')); return; } if ((M - m) % (n - 1)) { A.step(`${M - m} is not divisible by ${n - 1}: there is no common step.`, A.arr('arr', a)); A.step('No progression.', A.text('Result', false, 'bad')); return; } const s = (M - m) / (n - 1); A.step(`The step must be ${M - m} / ${n - 1} = ${s}.`, A.arr('wanted', a.map((_, i) => m + i * s))); for (let i = 0; i < n;) { const x = a[i]; if ((x - m) % s) { A.step(`${x} does not fit into the progression.`, A.arr('arr', a, { hl: { [i]: 'bad' } })); A.step('No progression.', A.text('Result', false, 'bad')); return; } const p = (x - m) / s; if (p === i) { A.step(`${x} is at its place.`, A.arr('arr', a, { hl: { [i]: 'ok' } })); i++; continue; } if (a[p] === x) { A.step(`${x} belongs to index ${p}, but an equal number is there already.`, A.arr('arr', a, { hl: { [i]: 'bad', [p]: 'bad' } })); A.step('No progression.', A.text('Result', false, 'bad')); return; } [a[i], a[p]] = [a[p], a[i]]; A.step(`${x} belongs to index ${p}: swap.`, A.arr('arr', a, { hl: { [i]: 'cur', [p]: 'ok' } })); } A.step('Every number has its place.', A.text('Result', true, 'ok'));
}
A.scenario('Possible', '[9,1,7,3,5]', () => run([9, 1, 7, 3, 5]));
A.scenario('Duplicate', '[1,3,3,7]', () => run([1, 3, 3, 7]));
""",
        ),
    ],
)
