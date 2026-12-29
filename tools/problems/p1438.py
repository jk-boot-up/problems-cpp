"""1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit"""

PROBLEM = dict(
    num=1438,
    slug='longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit',
    title='Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the length of the longest non-empty subarray in which the absolute difference between **any** two elements is at most `limit`
(equivalently, `max - min <= limit`).

**Example**
```
nums = [8,2,4,7],         limit = 4 → 2   ([2,4] or [4,7])
nums = [10,1,2,4,7,2],    limit = 5 → 4   ([2,4,7,2])
nums = [4,2,2,2,4,4,2,2], limit = 0 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static LongestSubarrayWithinLimit solution;

TEST(examples) {
    expectEqual(2, solution.longestSubarray({8, 2, 4, 7}, 4));
    expectEqual(4, solution.longestSubarray({10, 1, 2, 4, 7, 2}, 5));
    expectEqual(3, solution.longestSubarray({4, 2, 2, 2, 4, 4, 2, 2}, 0));
    expectEqual(1, solution.longestSubarray({5}, 0));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Keep the largest and the smallest number until the difference is too big.',
            approach=r"""
**Brute force.** The difference can only grow when more numbers are added, so stop at the first violation.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**
""",
            code=r"""
class LongestSubarrayWithinLimit {
public:
    int longestSubarray(const std::vector<int>& nums, int limit) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int low = nums[start], high = nums[start], end = start;
            while (end < std::ssize(nums)) {
                low = std::min(low, nums[end]);
                high = std::max(high, nums[end]);
                if (high - low > limit) break;
                ++end;
            }
            best = std::max(best, end - start);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let b = 0; A.step(`The difference may be at most ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let e = i, l = a[i], h = a[i]; while (e < a.length) { const L = Math.min(l, a[e]), H = Math.max(h, a[e]); if (H - L > k) break; l = L; h = H; e++; } const n = e - i > b; b = Math.max(b, e - i); A.step(`Start ${i}: ${l} to ${h}, length ${e - i}${e < a.length ? `; ${a[e]} differs too much` : ''}${n ? '. A new maximum' : ''}.`, A.arr('nums', a, { range: [i, e - 1], hl: { [i]: 'cur', ...(e < a.length ? { [e]: 'bad' } : {}) } }), A.vars({ low: l, high: h, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Limit 5', '[10,1,2,4,7,2]', () => run([10, 1, 2, 4, 7, 2], 5));
A.scenario('Limit 4', '[8,2,4,7]', () => run([8, 2, 4, 7], 4));
""",
        ),
        dict(
            name='Window with a sorted map',
            idea='A `std::map` knows the smallest and the largest number of the window.',
            approach=r"""
**Sliding window.** Add the right number with its count. While the largest and smallest keys differ too much, remove numbers on the left. Each number enters and leaves once.

* Time: **O(n log n)** — one insertion and one removal per number.
* Space: **O(n)** — the numbers of the window.
""",
            code=r"""
class LongestSubarrayWithinLimit {
public:
    int longestSubarray(const std::vector<int>& nums, int limit) {
        std::map<int, int> window;
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            ++window[nums[right]];
            while (window.rbegin()->first - window.begin()->first > limit) {
                auto entry = window.find(nums[left++]);
                if (--entry->second == 0) window.erase(entry);
            }
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  const W = []; let l = 0, b = 0; const V = (r, c) => [A.arr('nums', a, { range: [l, r], hl: { [r]: c } }), A.arr('window, sorted', W.slice().sort((x, y) => x - y), { noIdx: true })]; A.step(`The difference may be at most ${k}.`, A.arr('nums', a)); a.forEach((x, r) => { W.push(x); const d = () => Math.max(...W) - Math.min(...W); if (d() > k) A.step(`Add ${x}: the difference ${d()} is too large.`, V(r, 'bad')); let m = 0; while (d() > k) { W.splice(W.indexOf(a[l]), 1); l++; m++; } const n = W.length > b; b = Math.max(b, W.length); A.step(`${m ? `Remove ${m} on the left` : `Add ${x}`}: difference ${d()}, length ${W.length}${n ? ', a new maximum' : ''}.`, V(r, 'ok'), A.vars({ best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Limit 5', '[10,1,2,4,7,2]', () => run([10, 1, 2, 4, 7, 2], 5));
A.scenario('Limit 0', '[4,2,2,2,4,4,2,2]', () => run([4, 2, 2, 2, 4, 4, 2, 2], 0));
""",
        ),
        dict(
            name='Window with max/min deques',
            idea='Slide a window while two monotonic deques report its current max and min in O(1).',
            approach=r"""
**Two deques.** `maxQ` holds values in decreasing order and `minQ` in increasing order, so their fronts are the window's max and min. Add
`nums[hi]` to both (dropping smaller / larger values from the back). While `max - min > limit`, move `lo` right, removing `nums[lo]` from a
deque front if it is there.

* Time: **O(n)** — every value enters and leaves each deque once.
* Space: **O(n)** — the deques.
""",
            code=r"""
class LongestSubarrayWithinLimit {
public:
    int longestSubarray(const std::vector<int>& nums, int limit) {
        std::deque<int> maxQ;
        std::deque<int> minQ;
        int lo = 0, best = 0;
        for (int hi = 0; hi < std::ssize(nums); ++hi) {
            int v = nums[hi];
            while (!maxQ.empty() && maxQ.back() < v) maxQ.pop_back();
            while (!minQ.empty() && minQ.back() > v) minQ.pop_back();
            maxQ.push_back(v);
            minQ.push_back(v);
            while (maxQ.front() - minQ.front() > limit) {
                if (maxQ.front() == nums[lo]) maxQ.pop_front();
                if (minQ.front() == nums[lo]) minQ.pop_front();
                ++lo;
            }
            best = std::max(best, hi - lo + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(nums, limit) {
  const mx = [], mn = []; let lo = 0, best = 0;
  A.step(`Grow a window to the right; the max deque and min deque give its spread instantly. Keep max − min ≤ ${limit}.`, A.arr('nums', nums));
  for (let hi = 0; hi < nums.length; hi++) {
    const v = nums[hi];
    while (mx.length && mx[mx.length - 1] < v) mx.pop(); while (mn.length && mn[mn.length - 1] > v) mn.pop();
    mx.push(v); mn.push(v);
    let shrunk = 0;
    while (mx[0] - mn[0] > limit) { if (mx[0] === nums[lo]) mx.shift(); if (mn[0] === nums[lo]) mn.shift(); lo++; shrunk++; }
    best = Math.max(best, hi - lo + 1);
    A.step(`Add ${v}.${shrunk ? ` The spread was too large: drop ${shrunk} from the left.` : ''} Window max ${mx[0]}, min ${mn[0]}, length ${hi - lo + 1}.`, A.arr('nums', nums, { range: [lo, hi], hl: { [hi]: 'cur' } }), A.arr('max deque', mx), A.arr('min deque', mn), A.vars({ best }));
  }
  A.step(`Longest window: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Example', '[10,1,2,4,7,2], limit 5', () => run([10, 1, 2, 4, 7, 2], 5));
""",
        ),
    ],
)
