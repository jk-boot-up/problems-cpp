"""2958. Length of Longest Subarray With at Most K Frequency"""

PROBLEM = dict(
    num=2958,
    slug='length-of-longest-subarray-with-at-most-k-frequency',
    title='Length of Longest Subarray With at Most K Frequency',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
A subarray is good if no number occurs in it more than `k` times. Return the length of the longest good subarray.

**Example**
```
[1,2,3,1,2,3,1,2], k = 2 → 6
[1,2,1,2,1,2,1,2], k = 1 → 2
[5,5,5,5,5,5,5], k = 4   → 4
```

**Constraints**
* up to `10^5` numbers up to `10^9`
""",
    test=r"""
static AtMostKFrequency solution;

TEST(examples) {
    expectEqual(6, solution.maxSubarrayLength({1, 2, 3, 1, 2, 3, 1, 2}, 2));
    expectEqual(2, solution.maxSubarrayLength({1, 2, 1, 2, 1, 2, 1, 2}, 1));
    expectEqual(4, solution.maxSubarrayLength({5, 5, 5, 5, 5, 5, 5}, 4));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Go to the right from every start until a number occurs too often.',
            approach=r"""
**Brute force.** Begin with an empty map for each start.

* Time: **O(n²)** — all starts with up to `n` steps.
* Space: **O(n)** — the map.
""",
            code=r"""
class AtMostKFrequency {
public:
    int maxSubarrayLength(const std::vector<int>& nums, int k) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            MyHashMap<int, int> count;
            int j = i;
            while (j < std::ssize(nums) && (++count[nums[j]]) <= k) ++j;
            best = std::max(best, j - i);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  let b = 0; A.step(`Each number at most ${k} time${k > 1 ? 's' : ''}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const C = {}; let j = i; while (j < a.length && (C[a[j]] = (C[a[j]] || 0) + 1) <= k) j++; b = Math.max(b, j - i); A.step(`Start ${i}: ${j - i} number${j - i === 1 ? '' : 's'}${j < a.length ? `, then ${a[j]} occurs too often` : ' to the end'}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: 'cur', [j]: 'bad' } }), A.map('count', C), A.vars({ best: b })); } A.step(`Longest good subarray: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Every number twice', 'k = 2', () => run([1, 2, 3, 1, 2, 3, 1, 2], 2));
""",
        ),
        dict(
            name='Shrink until the count fits',
            idea='Only the number that was just added can occur too often.',
            approach=r"""
**Window with counters.** Add the number at the right end. If its count is now `k + 1`, remove numbers at the left until one copy of it has left the window. Then the window is good again.

* Time: **O(n)** — each number enters and leaves at most once.
* Space: **O(n)** — the map.
""",
            code=r"""
class AtMostKFrequency {
public:
    int maxSubarrayLength(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        int best = 0;
        for (int left = 0, right = 0; right < std::ssize(nums); ++right) {
            ++count[nums[right]];
            while (count.at(nums[right]) > k) --count[nums[left++]];
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  const C = {}; let l = 0, b = 0; A.step(`Each number at most ${k} time${k > 1 ? 's' : ''}.`, A.arr('nums', a)); a.forEach((x, r) => { C[x] = (C[x] || 0) + 1; const s = l; while (C[x] > k) C[a[l++]]--; b = Math.max(b, r - l + 1); A.step(l > s ? `${x} occurs too often: move the left end to ${l}.` : `Add ${x}.`, A.arr('nums', a, { range: [l, r], hl: { ...Object.fromEntries([...Array(l - s).keys()].map(i => [s + i, 'bad'])), [r]: 'ok' } }), A.map('count', C, { hl: x }), A.vars({ length: r - l + 1, best: b })); }); A.step(`Longest good subarray: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Every number twice', 'k = 2', () => run([1, 2, 3, 1, 2, 3, 1, 2], 2));
A.scenario('One frequent number', 'k = 1', () => run([4, 1, 4, 4, 2, 3, 4], 1));
""",
        ),
    ],
)
