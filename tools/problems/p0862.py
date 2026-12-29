"""862. Shortest Subarray with Sum at Least K"""

PROBLEM = dict(
    num=862,
    slug='shortest-subarray-with-sum-at-least-k',
    title='Shortest Subarray with Sum at Least K',
    diff='Hard',
    topic='Queue',
    spec=r"""
`nums` may contain negative numbers. Return the length of the shortest non-empty contiguous subarray with a sum of at least `k`, or -1.

**Example**
```
[1], k = 1      → 1
[1,2], k = 4    → -1
[2,-1,2], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^9`
""",
    test=r"""
static ShortestSubarrayAtLeastK solution;

TEST(examples) {
    expectEqual(1, solution.shortestSubarray({1}, 1));
    expectEqual(-1, solution.shortestSubarray({1, 2}, 4));
    expectEqual(3, solution.shortestSubarray({2, -1, 2}, 3));
    expectEqual(2, solution.shortestSubarray({84, -37, 32, 40, 95}, 135));
    expectEqual(3, solution.shortestSubarray({84, -37, 32, 40, 95}, 167));
}
""",
    versions=[
        dict(
            name='Sum from every start',
            idea='Extend each start until the sum is large enough.',
            approach=r"""
**Brute force.** With negative numbers a simple sliding window fails, but for a fixed start the first end that reaches `k` is the best one.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
""",
            code=r"""
class ShortestSubarrayAtLeastK {
public:
    int shortestSubarray(const std::vector<int>& nums, int k) {
        int best = std::ssize(nums) + 1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (sum < k) continue;
                best = std::min(best, j - i + 1);
                break;
            }
        }
        return best > std::ssize(nums) ? -1 : best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let b = Infinity; A.step(`Extend each start until the sum is at least ${k}.`, A.arr('nums', a)); a.forEach((_, i) => { let s = 0, j = i; for (; j < a.length; j++) { s += a[j]; if (s >= k) break; } const ok = j < a.length; if (ok) b = Math.min(b, j - i + 1); A.step(ok ? `From ${i}: sum ${s} after ${j - i + 1} number${j > i ? 's' : ''}.` : `From ${i}: ${k} is never reached.`, A.arr('nums', a, { range: [i, Math.min(j, a.length - 1)], hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ best: b === Infinity ? '–' : b })); }); A.step(`Shortest length: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Later start wins', '[4,-3,3,4,1], k = 7', () => run([4, -3, 3, 4, 1], 7));
""",
        ),
        dict(
            name='Monotonic deque of prefix sums',
            idea='A start is useless once a later start has an equal or smaller prefix sum, and finished once it has matched.',
            approach=r"""
**Two reasons to drop a start.** The sum of `i..j-1` is `p[j] - p[i]`. The deque holds possible starts with rising prefix sums. If the front already gives at least `k`, record the length and drop it, since later ends are only longer. At the back, drop starts whose prefix is at least `p[j]`: `j`
is a later and better start.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(n)** — prefix sums and deque.
""",
            code=r"""
class ShortestSubarrayAtLeastK {
public:
    int shortestSubarray(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums), best = n + 1;
        std::vector<long long> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + nums[i];
        std::deque<int> starts;
        for (int j = 0; j <= n; ++j) {
            while (!starts.empty() && prefix[j] - prefix[starts.front()] >= k) {
                best = std::min(best, j - starts.front());
                starts.pop_front();
            }
            while (!starts.empty() && prefix[starts.back()] >= prefix[j]) starts.pop_back();
            starts.push_back(j);
        }
        return best > n ? -1 : best;
    }
};
""",
            trace=r"""
function run(a, k) {
  const p = [0]; a.forEach(x => p.push(p.at(-1) + x)); const q = []; let b = Infinity; A.step('Build prefix sums. A subarray sum is the difference of two of them.', A.arr('nums', a), A.arr('prefix', p));
  p.forEach((x, j) => { const f = [], w = []; while (q.length && x - p[q[0]] >= k) { const i = q.shift(); f.push(i); b = Math.min(b, j - i); } while (q.length && p[q.at(-1)] >= x) w.push(q.pop()); q.push(j); A.step(`Prefix ${x} at ${j}. ${f.length ? `Start${f.length > 1 ? 's' : ''} ${f.join(', ')} reach${f.length > 1 ? '' : 'es'} ${k}: length ${j - f.at(-1)}. ` : ''}${w.length ? `Drop start${w.length > 1 ? 's' : ''} ${w.join(', ')}: ${j} is later and not larger.` : f.length ? '' : `No start reaches ${k} yet.`}`, A.arr('prefix', p, { hl: { ...Object.fromEntries(q.map(i => [i, 'sel'])), ...Object.fromEntries(w.map(i => [i, 'bad'])), ...Object.fromEntries(f.map(i => [i, 'ok'])), [j]: 'cur' } }), A.arr('deque of starts', q, { noIdx: true }), A.vars({ best: b === Infinity ? '–' : b })); });
  A.step(b === Infinity ? 'No subarray is large enough.' : `Shortest length: ${b}.`, A.text('Result', b === Infinity ? -1 : b, b === Infinity ? 'bad' : 'ok'));
}
A.scenario('A negative number inside', '[2,-1,2], k = 3', () => run([2, -1, 2], 3));
A.scenario('Later start wins', '[4,-3,3,4,1], k = 7', () => run([4, -3, 3, 4, 1], 7));
""",
        ),
    ],
)
