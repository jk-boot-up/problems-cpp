"""2461. Maximum Sum of Distinct Subarrays With Length K"""

PROBLEM = dict(
    num=2461,
    slug='maximum-sum-of-distinct-subarrays-with-length-k',
    title='Maximum Sum of Distinct Subarrays With Length K',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the largest sum of a subarray of length `k` whose elements are all different, or 0.

**Example**
```
[1,5,4,2,9,9,9], k = 3 → 15
[4,4,4], k = 3         → 0
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`
""",
    test=r"""
static DistinctWindowSum solution;

TEST(examples) {
    expectEqual(15LL, solution.maximumSubarraySum({1, 5, 4, 2, 9, 9, 9}, 3));
    expectEqual(0LL, solution.maximumSubarraySum({4, 4, 4}, 3));
    expectEqual(9LL, solution.maximumSubarraySum({9, 9}, 1));
    expectEqual(12LL, solution.maximumSubarraySum({1, 2, 1, 5, 6}, 3));
}
""",
    versions=[
        dict(
            name='Check every window',
            idea='Collect the elements of each window in a set.',
            approach=r"""
**Brute force.** Stop at the first duplicate of a window.

* Time: **O(n · k)** — `k` elements per window.
* Space: **O(k)** — the set.
""",
            code=r"""
class DistinctWindowSum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        long long best = 0;
        for (int from = 0; from + k <= std::ssize(nums); ++from) {
            MyHashSet<int> seen;
            long long sum = 0;
            for (int i = from; i < from + k; ++i) {
                seen.insert(nums[i]);
                sum += nums[i];
            }
            if (std::ssize(seen) == k) best = std::max(best, sum);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  let b = 0; A.step(`Check all windows of length ${k}.`, A.arr('nums', a)); for (let f = 0; f + k <= a.length; f++) { const w = a.slice(f, f + k), S = new Set(w), s = w.reduce((x, y) => x + y), o = S.size === k; if (o) b = Math.max(b, s); A.step(o ? `${w.join(' + ')} = ${s}.` : `${w.join(', ')} has a duplicate.`, A.arr('nums', a, { range: [f, f + k - 1], hl: { ...Object.fromEntries(w.map((x, j) => [f + j, w.indexOf(x) !== w.lastIndexOf(x) ? 'bad' : 'ok'])) } }), A.hashTable('set', S), A.vars({ best: b })); } A.step(b ? `Largest sum: ${b}.` : 'No window with different elements.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Duplicates at the end', 'k = 3', () => run([1, 5, 4, 2, 9, 9, 9], 3));
""",
        ),
        dict(
            name='Window that shrinks at duplicates',
            idea='Remember the last position of each value; the window must begin after a duplicate and be at most k long.',
            approach=r"""
**Moving start.** For each new element, the start must be behind its previous occurrence and at least `i - k + 1`. Subtract the elements that leave. If the window has exactly `k` elements, its sum is a candidate.

* Time: **O(n)** — each element enters and leaves once.
* Space: **O(n)** — the last positions.
""",
            code=r"""
class DistinctWindowSum {
public:
    long long maximumSubarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> last;
        long long sum = 0, best = 0;
        int from = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            sum += nums[i];
            int start = std::max(from, std::max(i - k + 1, last.getOrDefault(nums[i], -1) + 1));
            while (from < start) sum -= nums[from++];
            last[nums[i]] = i;
            if (i - from + 1 == k) best = std::max(best, sum);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  const L = {}; let s = 0, b = 0, f = 0; A.step(`Look for ${k} different neighbours with a large sum.`, A.arr('nums', a)); a.forEach((x, i) => { s += x; const p = L[x] ?? -1, g = Math.max(f, i - k + 1, p + 1), t = p + 1 > Math.max(f, i - k + 1) ? `${x} was at ${p}: start behind it` : g > f ? 'the window would be too long: drop the first element' : 'no conflict'; while (f < g) s -= a[f++]; L[x] = i; const o = i - f + 1 === k; if (o) b = Math.max(b, s); A.step(`Add ${x}: ${t}.${o ? ` Sum ${s}.` : ''}`, A.arr('nums', a, { range: [f, i], hl: { [i]: o ? 'ok' : 'cur' } }), A.vars({ sum: s, length: i - f + 1, best: b })); }); A.step(b ? `Largest sum: ${b}.` : 'No window with different elements.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Duplicates at the end', 'k = 3', () => run([1, 5, 4, 2, 9, 9, 9], 3));
A.scenario('Restart after a duplicate', 'k = 3', () => run([3, 8, 8, 2, 5, 3], 3));
""",
        ),
    ],
)
