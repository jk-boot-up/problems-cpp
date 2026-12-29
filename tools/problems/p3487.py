"""3487. Maximum Unique Subarray Sum After Deletion"""

PROBLEM = dict(
    num=3487,
    slug='maximum-unique-subarray-sum-after-deletion',
    title='Maximum Unique Subarray Sum After Deletion',
    diff='Easy',
    topic='Greedy',
    spec=r"""
Delete any numbers of the array, but not all. Then choose a subarray in which all values are different. Return its largest possible sum.

**Example**
```
[1,2,3,4,5]         → 15
[1,1,0,1,1]         → 1
[1,2,-1,-2,1,0,-1]  → 3
```

**Constraints**
* up to `100` numbers from `-100` to `100`
""",
    test=r"""
static UniqueSubarraySum solution;

TEST(examples) {
    expectEqual(15, solution.maxSum({1, 2, 3, 4, 5}));
    expectEqual(1, solution.maxSum({1, 1, 0, 1, 1}));
    expectEqual(3, solution.maxSum({1, 2, -1, -2, 1, 0, -1}));
    expectEqual(-5, solution.maxSum({-100, -5, -5}));
}
""",
    versions=[
        dict(
            name='Sort and go down',
            idea='In sorted order, equal numbers are neighbours.',
            approach=r"""
**From the largest number down.** Always take the first one. Then add each further number as long as it is positive, and skip it if it equals the one before.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class UniqueSubarraySum {
public:
    int maxSum(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int sum = sorted.back();
        for (int i = std::ssize(sorted) - 2; i >= 0 && sorted[i] > 0; --i)
            if (sorted[i] != sorted[i + 1]) sum += sorted[i];
        return sum;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = s.length, H = { [n - 1]: 'ok' }; let t = s[n - 1]; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them.', A.arr('sorted', s)); A.step(`Always take the largest number ${t}.`, A.arr('sorted', s, { hl: H }), A.vars({ sum: t })); for (let i = n - 2; i >= 0; i--) { if (s[i] <= 0) { A.step(`${s[i]} is not positive: stop.`, A.arr('sorted', s, { hl: { ...H, [i]: 'bad' } }), A.vars({ sum: t })); break; } const o = s[i] !== s[i + 1]; if (o) { t += s[i]; H[i] = 'ok'; } A.step(o ? `Add ${s[i]}.` : `${s[i]} again: skip it.`, A.arr('sorted', s, { hl: { ...H, [i]: o ? 'ok' : 'bad' } }), A.vars({ sum: t })); } A.step(`Sum ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Duplicates and negatives', '[1,2,-1,-2,1,0,-1]', () => run([1, 2, -1, -2, 1, 0, -1]));
A.scenario('Only negatives', '[-7,-3,-3,-9]', () => run([-7, -3, -3, -9]));
""",
        ),
        dict(
            name='Sum of different positive numbers',
            idea='Deletions remove everything disturbing, so take each positive value once.',
            approach=r"""
**Free choice.** Because of the deletions, any subset can become the subarray. Every different positive value helps once; zeros and negative numbers never do. If there is no positive value, one number must still be chosen: the largest.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 101 marks.
""",
            code=r"""
class UniqueSubarraySum {
public:
    int maxSum(const std::vector<int>& nums) {
        std::vector<bool> used(101);
        int sum = 0, largest = nums[0];
        for (int x : nums) {
            largest = std::max(largest, x);
            if (x <= 0 || used[x]) continue;
            used[x] = true;
            sum += x;
        }
        return largest > 0 ? sum : largest;
    }
};
""",
            trace=r"""
function run(a) {
  const U = new Set(), H = {}; let s = 0, m = -Infinity; A.step('Take each positive value once.', A.arr('nums', a)); a.forEach((x, i) => { m = Math.max(m, x); const o = x > 0 && !U.has(x); if (o) { U.add(x); s += x; H[i] = 'ok'; } A.step(o ? `Take ${x}.` : x > 0 ? `${x} is already used: delete it.` : `${x} does not help: delete it.`, A.arr('nums', a, { hl: { ...H, [i]: o ? 'ok' : 'bad' } }), A.arr('used', [...U], { noIdx: true }), A.vars({ sum: s, largest: m })); }); const r = m > 0 ? s : m; A.step(m > 0 ? `Sum ${s}.` : `No positive number: keep only the largest, ${m}.`, A.text('Result', r, 'ok'));
}
A.scenario('Duplicates and negatives', '[1,2,-1,-2,1,0,-1]', () => run([1, 2, -1, -2, 1, 0, -1]));
A.scenario('Only negatives', '[-7,-3,-3,-9]', () => run([-7, -3, -3, -9]));
""",
        ),
    ],
)
