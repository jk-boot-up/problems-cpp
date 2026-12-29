"""1664. Ways to Make a Fair Array"""

PROBLEM = dict(
    num=1664,
    slug='ways-to-make-a-fair-array',
    title='Ways to Make a Fair Array',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Return the number of indices whose removal leaves an array in which the sum at even indices equals the sum at odd indices.

**Example**
```
[2,1,6,4] → 1   (remove index 1: 2 + 4 = 6)
[1,1,1]   → 3
[1,2,3]   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static WaysToMakeFair solution;

TEST(examples) {
    expectEqual(1, solution.waysToMakeFair({2, 1, 6, 4}));
    expectEqual(3, solution.waysToMakeFair({1, 1, 1}));
    expectEqual(0, solution.waysToMakeFair({1, 2, 3}));
    expectEqual(1, solution.waysToMakeFair({5}));
}
""",
    versions=[
        dict(
            name='Remove and add up',
            idea='Compute both sums from scratch for every removal.',
            approach=r"""
**Brute force.** Elements after the removed one move by one place, so their parity flips.

* Time: **O(n²)** — a full pass per index.
* Space: **O(1)**
""",
            code=r"""
class WaysToMakeFair {
public:
    int waysToMakeFair(const std::vector<int>& nums) {
        int ways = 0;
        for (int skip = 0; skip < std::ssize(nums); ++skip) {
            int difference = 0;
            for (int i = 0; i < std::ssize(nums); ++i) {
                if (i == skip) continue;
                int at = i < skip ? i : i - 1;
                difference += at % 2 == 0 ? nums[i] : -nums[i];
            }
            if (difference == 0) ++ways;
        }
        return ways;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let w = 0; A.step('Remove each index and add up the rest.', A.arr('nums', a)); a.forEach((_, i) => { const b = a.filter((_, j) => j !== i), e = b.reduce((s, x, k) => s + (k % 2 ? 0 : x), 0), o = b.reduce((s, x, k) => s + (k % 2 ? x : 0), 0); if (e === o) w++; A.step(`Without index ${i}: even ${e}, odd ${o}.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.arr('rest', b, { hl: Object.fromEntries(b.map((_, k) => [k, k % 2 ? 'alt' : 'sel'])) }), A.vars({ ways: w })); }); A.step(`${w} way${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('One way', '[2,1,6,4]', () => run([2, 1, 6, 4]));
""",
        ),
        dict(
            name='Sides swap after the removal',
            idea='Removing an element turns even indices on its right into odd ones and vice versa.',
            approach=r"""
**Four sums.** Keep the even and odd sums on the left and on the right of the current index. After removing it, the even sum is `leftEven + rightOdd` and the odd sum `leftOdd + rightEven`.

* Time: **O(n)** — two passes.
* Space: **O(1)**
""",
            code=r"""
class WaysToMakeFair {
public:
    int waysToMakeFair(const std::vector<int>& nums) {
        std::vector<int> left(2);
        std::vector<int> right(2);
        for (int i = 0; i < std::ssize(nums); ++i) right[i % 2] += nums[i];
        int ways = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            right[i % 2] -= nums[i];
            if (left[0] + right[1] == left[1] + right[0]) ++ways;
            left[i % 2] += nums[i];
        }
        return ways;
    }
};
""",
            trace=r"""
function run(a) {
  const l = [0, 0], r = [0, 0]; let w = 0; a.forEach((x, i) => (r[i % 2] += x)); A.step('At first everything is on the right side.', A.arr('nums', a), A.vars({ 'right even': r[0], 'right odd': r[1] })); a.forEach((x, i) => { r[i % 2] -= x; const e = l[0] + r[1], o = l[1] + r[0]; if (e === o) w++; A.step(`Remove index ${i}: even ${l[0]} + ${r[1]} = ${e}, odd ${l[1]} + ${r[0]} = ${o}. ${e === o ? 'Fair!' : 'Not fair.'}`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((_, j) => [j, (j < i ? j : j + 1) % 2 ? 'alt' : 'sel'])), [i]: e === o ? 'ok' : 'bad' } }), A.vars({ 'left even': l[0], 'left odd': l[1], 'right even': r[0], 'right odd': r[1], ways: w })); l[i % 2] += x; }); A.step(`${w} way${w === 1 ? '' : 's'}.`, A.text('Result', w, 'ok'));
}
A.scenario('One way', '[2,1,6,4]', () => run([2, 1, 6, 4]));
A.scenario('Every index works', '[1,1,1]', () => run([1, 1, 1]));
""",
        ),
    ],
)
