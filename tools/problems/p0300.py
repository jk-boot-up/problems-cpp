"""300. Longest Increasing Subsequence"""

PROBLEM = dict(
    num=300,
    slug='longest-increasing-subsequence',
    title='Longest Increasing Subsequence',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return the length of the longest **strictly increasing subsequence** of `nums` (elements in order, not necessarily contiguous).

**Example**
```
[10,9,2,5,3,7,101,18] → 4   ([2,3,7,101])
[0,1,0,3,2,3]         → 4
[7,7,7,7]             → 1
```

**Constraints**
* `1 <= nums.length <= 2500`

**Follow-up:** O(n log n).
""",
    test=r"""
static LongestIncreasingSubsequence solution;

TEST(examples) {
    expectEqual(4, solution.lengthOfLIS({10, 9, 2, 5, 3, 7, 101, 18}));
    expectEqual(4, solution.lengthOfLIS({0, 1, 0, 3, 2, 3}));
    expectEqual(1, solution.lengthOfLIS({7, 7, 7, 7}));
}

TEST(decreasing) { expectEqual(1, solution.lengthOfLIS({5, 4, 3, 2, 1})); }
""",
    versions=[
        dict(
            name='Quadratic DP',
            idea='len[i] = 1 + the longest len[j] over earlier j with nums[j] < nums[i].',
            approach=r"""
**O(n²) DP.** `len[i]` is the LIS ending at `i`: `1 + max(len[j])` for `j < i` with `nums[j] < nums[i]`.

* Time: **O(n²)** — every pair (j, i) is compared.
* Space: **O(n)** — the len array.
""",
            code=r"""
class LongestIncreasingSubsequence {
public:
    int lengthOfLIS(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 0;
        std::vector<int> len(n);
        for (int i = 0; i < n; ++i) {
            len[i] = 1;
            for (int j = 0; j < i; ++j) {
                if (nums[j] < nums[i]) len[i] = std::max(len[i], len[j] + 1);
            }
            best = std::max(best, len[i]);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const len = [];
  a.forEach((x, i) => {
    let b = 1, from = -1; for (let j = 0; j < i; j++) if (a[j] < x && len[j] + 1 > b) { b = len[j] + 1; from = j; }
    len.push(b);
    A.step(from >= 0 ? `len[${i}]: the best earlier smaller value is ${a[from]} (len ${len[from]}), so ${b}.` : `len[${i}]: no earlier value is smaller, so 1.`, A.arr('nums', a, { hl: { [i]: 'cur', ...(from >= 0 ? { [from]: 'sel' } : {}) } }), A.arr('len', len, { hl: { [i]: 'ok' } }));
  });
  A.step(`The answer is ${Math.max(...len)}.`, A.text('Result', Math.max(...len), 'ok'));
}
A.scenario('Classic', 'nums = [10,9,2,5,3,7,101,18]', () => run([10, 9, 2, 5, 3, 7, 101, 18]));
""",
        ),
        dict(
            name='Tails array + binary search',
            idea='Patience sorting: tails[k] is the smallest possible tail of an increasing subsequence of length k + 1.',
            approach=r"""
**Smallest tails.** Keep `tails` sorted: `tails[k]` is the smallest tail value of any increasing subsequence of length `k + 1`. For each
`x`, binary-search the first tail `>= x` and replace it with `x` (or append `x` if all tails are smaller). The length of `tails` is the
answer (its contents are not necessarily a real subsequence).

* Time: **O(n log n)** — one binary search per element.
* Space: **O(n)** — the tails array.
""",
            code=r"""
class LongestIncreasingSubsequence {
public:
    int lengthOfLIS(const std::vector<int>& nums) {
        std::vector<int> tails(nums.size());
        int size = 0;
        for (int x : nums) {
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (tails[mid] < x) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = x;
            if (lo == size) ++size;
        }
        return size;
    }
};
""",
            trace=r"""
function run(a) {
  const tails = [];
  A.step('tails[k] is the smallest value that can end an increasing subsequence of length k + 1. Smaller tails leave more room to grow.', A.arr('nums', a), A.arr('tails', tails));
  a.forEach((x, i) => {
    let lo = 0, hi = tails.length; while (lo < hi) { const mid = (lo + hi) >> 1; if (tails[mid] < x) lo = mid + 1; else hi = mid; }
    const append = lo === tails.length, old = tails[lo]; tails[lo] = x;
    A.step(append ? `${x} is larger than every tail, so it extends the longest subsequence to length ${tails.length}.` : `${x} replaces ${old} as the smallest tail for length ${lo + 1}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('tails', tails, { hl: { [lo]: append ? 'ok' : 'alt' } }));
  });
  A.step(`The tails array has length ${tails.length}, so the LIS has length ${tails.length}.`, A.text('Result', tails.length, 'ok'));
}
A.scenario('Classic', 'nums = [10,9,2,5,3,7,101,18]', () => run([10, 9, 2, 5, 3, 7, 101, 18]));
A.scenario('Replacements matter', 'nums = [0,8,4,12,2,10,6,14]', () => run([0, 8, 4, 12, 2, 10, 6, 14]));
""",
        ),
    ],
)
