"""2044. Count Number of Maximum Bitwise-OR Subsets"""

PROBLEM = dict(
    num=2044,
    slug='count-number-of-maximum-bitwise-or-subsets',
    title='Count Number of Maximum Bitwise-OR Subsets',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
The largest possible OR of a subset is the OR of all numbers. Return how many non-empty subsets reach it; subsets with different indices are different.

**Example**
```
[3,1]     → 2
[2,2,2]   → 7
[3,2,1,5] → 6
```

**Constraints**
* `1 <= nums.length <= 16`
""",
    test=r"""
static MaximumOrSubsets solution;

TEST(examples) {
    expectEqual(2, solution.countMaxOrSubsets({3, 1}));
    expectEqual(7, solution.countMaxOrSubsets({2, 2, 2}));
    expectEqual(6, solution.countMaxOrSubsets({3, 2, 1, 5}));
    expectEqual(1, solution.countMaxOrSubsets({4}));
}
""",
    versions=[
        dict(
            name='All subsets as bitmasks',
            idea='Compute the OR of each subset from a smaller one.',
            approach=r"""
**Table.** Removing the lowest set bit of a mask gives a subset whose OR is already known; combine it with the number of this bit.

* Time: **O(2^n)** — constant work per subset.
* Space: **O(2^n)** — the table.
""",
            code=r"""
class MaximumOrSubsets {
public:
    int countMaxOrSubsets(const std::vector<int>& nums) {
        int all = 1 << static_cast<int>(nums.size()), count = 0;
        std::vector<int> or_(all);
        for (int mask = 1; mask < all; ++mask)
            or_[mask] = or_[mask & (mask - 1)] | nums[std::countr_zero(static_cast<unsigned>(mask))];
        for (int x : or_)
            if (x == or_[all - 1]) ++count;
        return count;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(a) {
  const n = a.length, O = [0]; A.step('Each binary number stands for a subset.', A.arr('nums', a)); for (let m = 1; m < 1 << n; m++) { const l = Math.log2(m & -m), p = m & (m - 1); O[m] = O[p] | a[l]; A.step(`Subset ${m.toString(2).padStart(n, '0')}: ${O[p]} | ${a[l]} = ${O[m]}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, (m >> i) & 1 ? (i === l ? 'cur' : 'alt') : ''])) }), A.arr('or', O, { hl: { [m]: 'ok', [p]: 'alt' } })); } const M = O.at(-1), c = O.filter(x => x === M).length; A.step(`The maximum is ${M}.`, A.arr('or', O, { hl: Object.fromEntries(O.map((x, i) => [i, x === M ? 'ok' : ''])) })); A.step(`${c} subsets.`, A.text('Result', c, 'ok'));
}
A.scenario('Different numbers', '[3,2,1,5]', () => run([3, 2, 1, 5]));
""",
        ),
        dict(
            name='Stop when the maximum is reached',
            idea='As soon as a subset has the maximum OR, all ways to continue it count at once.',
            approach=r"""
**Take or leave, with a shortcut.** Decide for each number whether it belongs to the subset. OR never loses bits, so once the maximum is reached, the remaining `r` numbers can be chosen freely: `2^r` subsets.

* Time: **O(2^n)** — in the worst case; the shortcut often saves most of it.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MaximumOrSubsets {
public:
    int countMaxOrSubsets(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max |= x;
        return count(nums, 0, 0, max);
    }

private:
    int count(const std::vector<int>& nums, int i, int or_, int max) {
        if (or_ == max) return 1 << (static_cast<int>(nums.size()) - i);
        if (i == std::ssize(nums)) return 0;
        return count(nums, i + 1, or_, max) + count(nums, i + 1, or_ | nums[i], max);
    }
};
""",
            trace=r"""
function run(a) {
  const M = a.reduce((x, y) => x | y), n = a.length, C = []; let t = 0; A.step(`The OR of all numbers is ${M}.`, A.arr('nums', a), A.arr('in binary', a.map(x => x.toString(2).padStart(M.toString(2).length, '0')))); const V = c => A.arr('nums', a, { hl: Object.fromEntries(C.map((x, i) => [i, x ? c : ''])) }); const f = (i, o) => { if (o === M) { const w = 1 << (n - i); t += w; A.step(`${a.filter((_, j) => C[j]).join(', ')}: maximum reached, ${n - i} number${n - i === 1 ? '' : 's'} free: ${w} subset${w > 1 ? 's' : ''}.`, V('ok'), A.vars({ or: o, count: t })); return; } if (i === n) { A.step(`${a.filter((_, j) => C[j]).join(', ') || 'Nothing'}: OR ${o}, not the maximum.`, V('bad'), A.vars({ or: o, count: t })); return; } C[i] = false; f(i + 1, o); C[i] = true; f(i + 1, o | a[i]); C.length = i; }; f(0, 0); A.step(`${t} subsets.`, A.text('Result', t, 'ok'));
}
A.scenario('Different numbers', '[3,2,1,5]', () => run([3, 2, 1, 5]));
A.scenario('Equal numbers', '[2,2,2]', () => run([2, 2, 2]));
""",
        ),
    ],
)
