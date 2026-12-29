"""1838. Frequency of the Most Frequent Element"""

PROBLEM = dict(
    num=1838,
    slug='frequency-of-the-most-frequent-element',
    title='Frequency of the Most Frequent Element',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
In one operation you may increase any element by 1. With at most `k` operations, return the largest possible frequency of a single value.

**Example**
```
nums = [1,2,4],    k = 5 → 3   (raise 1 and 2 to 4)
nums = [1,4,8,13], k = 5 → 2
nums = [3,9,6],    k = 2 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`, `1 <= k <= 10^5`
""",
    test=r"""
static MostFrequentAfterIncrements solution;

TEST(examples) {
    expectEqual(3, solution.maxFrequency({1, 2, 4}, 5));
    expectEqual(2, solution.maxFrequency({1, 4, 8, 13}, 5));
    expectEqual(1, solution.maxFrequency({3, 9, 6}, 2));
    expectEqual(4, solution.maxFrequency({7, 7, 7, 7}, 1));
}
""",
    versions=[
        dict(
            name='Raise to each number',
            idea='For every number, raise the next smaller ones as long as k allows it.',
            approach=r"""
**Brute force after sorting.** The final value is one of the given numbers. The cheapest numbers to raise are the next smaller ones, which stand directly to the left.

* Time: **O(n²)** — up to `n` steps to the left for each number.
* Space: **O(1)** — the array is sorted in place.
""",
            code=r"""
class MostFrequentAfterIncrements {
public:
    int maxFrequency(std::vector<int> nums, int k) {
        std::sort(nums.begin(), nums.end());
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long left = k;
            int j = i;
            while (j >= 0 && nums[i] - nums[j] <= left) left -= nums[i] - nums[j--];
            best = std::max(best, i - j);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let b = 0; A.step('Sort the numbers.', A.arr('nums', a), A.vars({ k })); for (let i = 0; i < a.length; i++) { let l = k, j = i; while (j >= 0 && a[i] - a[j] <= l) l -= a[i] - a[j--]; const n = i - j > b; b = Math.max(b, i - j); A.step(`Raise to ${a[i]}: ${i - j} number${i - j > 1 ? 's' : ''} for ${k - l} step${k - l === 1 ? '' : 's'}${j >= 0 ? `; ${a[j]} would need ${a[i] - a[j]}, but ${l} ${l === 1 ? 'is' : 'are'} left` : ''}${n ? '. A new maximum' : ''}.`, A.arr('nums', a, { range: [j + 1, i], hl: { [i]: 'cur', ...(j >= 0 ? { [j]: 'bad' } : {}) } }), A.vars({ left: l, best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('All three', '[1,2,4], k = 5', () => run([1, 2, 4], 5));
A.scenario('Large distances', '[1,4,8,13], k = 5', () => run([1, 4, 8, 13], 5));
""",
        ),
        dict(
            name='Sort + sliding window',
            idea='Sort; a window can all be raised to its largest value if largest × length − window sum ≤ k.',
            approach=r"""
**Raise to the right end.** Only increases are allowed, so the target value should be an existing element and the elements raised to it
should be the closest smaller ones. After sorting, a window `[lo, hi]` can be made all equal to `nums[hi]` at a cost of
`nums[hi] · len - sum`. Grow `hi`; shrink `lo` while the cost exceeds `k`. Use `long long` for the product.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MostFrequentAfterIncrements {
public:
    int maxFrequency(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        long long sum = 0;
        int lo = 0, best = 0;
        for (int hi = 0; hi < std::ssize(a); ++hi) {
            sum += a[hi];
            while (static_cast<long long>(a[hi]) * (hi - lo + 1) - sum > k) sum -= a[lo++];
            best = std::max(best, hi - lo + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(nums, k) {
  const a = nums.slice().sort((x, y) => x - y); let sum = 0, lo = 0, best = 0;
  A.step(`Sort. Try to raise a window of numbers up to its right end, spending at most ${k}.`, A.arr('sorted', a), A.vars({ k }));
  for (let hi = 0; hi < a.length; hi++) {
    sum += a[hi]; let dropped = 0;
    while (a[hi] * (hi - lo + 1) - sum > k) { sum -= a[lo++]; dropped++; }
    const cost = a[hi] * (hi - lo + 1) - sum; best = Math.max(best, hi - lo + 1);
    A.step(`Target ${a[hi]}: ${dropped ? `drop ${dropped} from the left; ` : ''}raising the window costs ${a[hi]} × ${hi - lo + 1} − ${sum} = ${cost}.`, A.arr('sorted', a, { range: [lo, hi], hl: { [hi]: 'cur' } }), A.vars({ cost, best }));
  }
  A.step(`Best frequency: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('All three', '[1,2,4], k = 5', () => run([1, 2, 4], 5));
A.scenario('Window slides', '[1,4,8,13], k = 5', () => run([1, 4, 8, 13], 5));
""",
        ),
    ],
)
