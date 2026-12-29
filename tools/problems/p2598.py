"""2598. Smallest Missing Non-negative Integer After Operations"""

PROBLEM = dict(
    num=2598,
    slug='smallest-missing-non-negative-integer-after-operations',
    title='Smallest Missing Non-negative Integer After Operations',
    diff='Medium',
    topic='Math',
    spec=r"""
In one operation, add `value` to an element or subtract it. Any number of operations is allowed. Return the largest possible smallest missing non-negative integer.

**Example**
```
[1,-10,7,13,6,8], value = 5 → 4
[1,-10,7,13,6,8], value = 7 → 2
```

**Constraints**
* `1 <= nums.length, value <= 10^5`
""",
    test=r"""
static MaximumMex solution;

TEST(examples) {
    expectEqual(4, solution.findSmallestInteger({1, -10, 7, 13, 6, 8}, 5));
    expectEqual(2, solution.findSmallestInteger({1, -10, 7, 13, 6, 8}, 7));
    expectEqual(3, solution.findSmallestInteger({5, 5, 5}, 1));
    expectEqual(0, solution.findSmallestInteger({1}, 2));
}
""",
    versions=[
        dict(
            name='Search an element for each number',
            idea='For 0, 1, 2, …, look for an unused element that can become this number.',
            approach=r"""
**Greedy without counting.** It does not matter which element of the same remainder is used.

* Time: **O(n²)** — a search per produced number.
* Space: **O(n)** — the marks.
""",
            code=r"""
class MaximumMex {
public:
    int findSmallestInteger(const std::vector<int>& nums, int value) {
        std::vector<bool> used(nums.size());
        for (int mex = 0;; ++mex) {
            int i = 0;
            while (i < std::ssize(nums) && (used[i] || (((nums[i] - mex) % value + value) % value) != 0)) ++i;
            if (i == std::ssize(nums)) return mex;
            used[i] = true;
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, v) {
  const U = {}; A.step(`Steps of ${v} are allowed.`, A.arr('nums', a)); for (let m = 0; ; m++) { const i = a.findIndex((x, k) => !U[k] && (x - m) % v === 0); if (i < 0) { A.step(`No free element can become ${m}.`, A.arr('nums', a, { hl: U })); A.step(`Largest possible missing number: ${m}.`, A.text('Result', m, 'ok')); return; } A.step(`${a[i]} becomes ${m}${a[i] === m ? ' without a change' : ''}.`, A.arr('nums', a, { hl: { ...U, [i]: 'ok' } }), A.vars({ mex: m + 1 })); U[i] = 'sel'; } }
A.scenario('Each remainder used once', 'value = 5', () => run([1, -10, 7, 13, 6, 8], 5));
""",
        ),
        dict(
            name='Count the remainders',
            idea='Adding or subtracting value keeps the remainder, so each number can become any number with its remainder.',
            approach=r"""
**Supply per remainder.** Produce 0, 1, 2, … in this order; the number `m` uses one element with remainder `m mod value`. The first number without a supply is the answer. For negative numbers, `(x % value + value) % value` gives the right remainder.

* Time: **O(n + value)** — counting, then at most `n + 1` numbers.
* Space: **O(value)** — one counter per remainder.
""",
            code=r"""
class MaximumMex {
public:
    int findSmallestInteger(const std::vector<int>& nums, int value) {
        std::vector<int> supply(value);
        for (int x : nums) ++supply[(x % value + value) % value];
        int mex = 0;
        while (supply[mex % value]-- > 0) ++mex;
        return mex;
    }
};
""",
            trace=r"""
function run(a, v) {
  const R = a.map(x => ((x % v) + v) % v), C = new Array(v).fill(0); A.step(`Remainders modulo ${v}.`, A.arr('nums', a), A.arr('remainder', R)); R.forEach(r => C[r]++); A.step('Count them.', A.arr('supply', C)); let m = 0; while (C[m % v]) { C[m % v]--; A.step(`${m} uses an element with remainder ${m % v}.`, A.arr('supply', C, { hl: { [m % v]: 'ok' } }), A.vars({ mex: m + 1 })); m++; } A.step(`Nothing is left for ${m} (remainder ${m % v}).`, A.arr('supply', C, { hl: { [m % v]: 'bad' } })); A.step(`Largest possible missing number: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Each remainder used once', 'value = 5', () => run([1, -10, 7, 13, 6, 8], 5));
A.scenario('Remainders used repeatedly', 'value = 2', () => run([4, 7, 2, 9, 5, 0], 2));
""",
        ),
    ],
)
