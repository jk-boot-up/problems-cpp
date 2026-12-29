"""1493. Longest Subarray of 1's After Deleting One Element"""

PROBLEM = dict(
    num=1493,
    slug='longest-subarray-of-1s-after-deleting-one-element',
    title="Longest Subarray of 1's After Deleting One Element",
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Delete exactly one element from a binary array. Return the length of the longest non-empty subarray of only `1`s in the result (0 if none).

**Example**
```
[1,1,0,1] → 3,   [0,1,1,1,0,1,1,0,1] → 5,   [1,1,1] → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static LongestSubarrayAfterDeleting solution;

TEST(examples) {
    expectEqual(3, solution.longestSubarray({1, 1, 0, 1}));
    expectEqual(5, solution.longestSubarray({0, 1, 1, 1, 0, 1, 1, 0, 1}));
    expectEqual(2, solution.longestSubarray({1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Ones on both sides',
            idea='Store the length of the run ending before and starting behind each index.',
            approach=r"""
**Delete each number once.** If index `i` is deleted, the run ending at `i - 1` joins the run starting at `i + 1`. Both lengths come from one pass in each direction. This also covers an array of ones only, since one number must always be deleted.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class LongestSubarrayAfterDeleting {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 0;
        std::vector<int> before(n + 1);
        std::vector<int> behind(n + 1);
        for (int i = 0; i < n; ++i) before[i + 1] = nums[i] == 1 ? before[i] + 1 : 0;
        for (int i = n - 1; i >= 0; --i) behind[i] = nums[i] == 1 ? behind[i + 1] + 1 : 0;
        for (int i = 0; i < n; ++i) best = std::max(best, before[i] + behind[i + 1]);
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, L = [0], R = new Array(n + 1).fill(0); a.forEach((x, i) => (L[i + 1] = x ? L[i] + 1 : 0)); for (let i = n - 1; i >= 0; i--) R[i] = a[i] ? R[i + 1] + 1 : 0; let b = 0; A.step('Count the ones in a row from the left.', A.arr('nums', a), A.arr('before each index', L.slice(0, n))); A.step('Count the ones in a row from the right.', A.arr('nums', a), A.arr('behind each index', R.slice(1))); for (let i = 0; i < n; i++) { const s = L[i] + R[i + 1], m = s > b; b = Math.max(b, s); A.step(`Delete index ${i}: ${L[i]} + ${R[i + 1]} = ${s}${m ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(L[i]).keys()].map(k => [i - 1 - k, m ? 'ok' : 'sel'])), ...Object.fromEntries([...Array(R[i + 1]).keys()].map(k => [i + 1 + k, m ? 'ok' : 'sel'])), [i]: 'bad' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs join', '[0,1,1,1,0,1,1,0,1]', () => run([0, 1, 1, 1, 0, 1, 1, 0, 1]));
A.scenario('Only ones', '[1,1,1]', () => run([1, 1, 1]));
""",
        ),
        dict(
            name='Sliding window with one zero',
            idea='A window with at most one zero; its length minus one (the deleted element) is a candidate.',
            approach=r"""
**At most one zero.** Same as Max Consecutive Ones III with `k = 1`, but one element must be deleted, so the answer is the window length
minus 1 (this also covers an all-ones array).

* Time: **O(n)** — one pass.
* Space: **O(1)** — a counter.
""",
            code=r"""
class LongestSubarrayAfterDeleting {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            if (nums[right] == 0) ++zeros;
            while (zeros > 1) {
                if (nums[left++] == 0) --zeros;
            }
            best = std::max(best, right - left);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let left = 0, zeros = 0, best = 0;
  for (let r = 0; r < a.length; r++) {
    if (!a[r]) zeros++;
    while (zeros > 1) { if (!a[left++]) zeros--; }
    best = Math.max(best, r - left);
    A.step(`Window ${left}..${r} has ${zeros} zero${zeros === 1 ? '' : 's'}; deleting one element leaves ${r - left} ones. Best ${best}.`, A.arr('nums', a, { range: [left, r], hl: Object.fromEntries(a.map((v, i) => [i, i >= left && i <= r && !v ? 'bad' : ''])) }), A.vars({ best }));
  }
  A.step(`Answer: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [0,1,1,1,0,1,1,0,1]', () => run([0, 1, 1, 1, 0, 1, 1, 0, 1]));
""",
        ),
    ],
)
