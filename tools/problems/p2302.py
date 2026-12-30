"""2302. Count Subarrays With Score Less Than K"""

PROBLEM = dict(
    num=2302,
    slug='count-subarrays-with-score-less-than-k',
    title='Count Subarrays With Score Less Than K',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
The score of a subarray is its sum times its length. Return the number of subarrays with a score strictly less than `k`.

**Example**
```
[2,1,4,3,5], k = 10 → 6
[1,1,1], k = 5      → 5
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^15`
""",
    test=r"""
static ScoreBelowK solution;

TEST(examples) {
    expectEqual(6LL, solution.countSubarrays({2, 1, 4, 3, 5}, 10));
    expectEqual(5LL, solution.countSubarrays({1, 1, 1}, 5));
    expectEqual(0LL, solution.countSubarrays({3, 4}, 1));
}
""",
    versions=[
        dict(
            name='Prefix sums and binary search',
            idea='For each end, search the first start whose score is low enough.',
            approach=r"""
**Monotone scores.** With a fixed end, the score falls when the start moves to the right. Prefix sums give each score in constant time, so bisection finds the first valid start.

* Time: **O(n log n)** — one search per end.
* Space: **O(n)** — the prefix sums.
""",
            code=r"""
class ScoreBelowK {
public:
    long long countSubarrays(const std::vector<int>& nums, long long k) {
        std::vector<long long> prefix(nums.size() + 1);
        long long total = 0;
        for (int end = 1; end <= std::ssize(nums); ++end) {
            prefix[end] = prefix[end - 1] + nums[end - 1];
            int lo = 0, hi = end;
            while (lo < hi) {
                int start = std::midpoint(lo, hi);
                if ((prefix[end] - prefix[start]) * (end - start) < k) hi = start;
                else lo = start + 1;
            }
            total += end - lo;
        }
        return total;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  const P = [0]; a.forEach(x => P.push(P.at(-1) + x)); let t = 0; A.step('Prefix sums give the sum of any subarray.', A.arr('nums', a), A.arr('prefix', P)); for (let e = 1; e <= a.length; e++) { let l = 0, h = e; const T = []; while (l < h) { const m = (l + h) >> 1, c = (P[e] - P[m]) * (e - m); T.push(`start ${m} has ${c}`); if (c < k) h = m; else l = m + 1; } t += e - l; A.step(`End ${e - 1}: ${T.join(', ')}. ${e - l ? `Valid from ${l} on` : 'No valid start'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(e - l).keys()].map(i => [l + i, 'ok'])), ...(e - l ? {} : { [e - 1]: 'bad' }) } }), A.arr('prefix', P, { hl: { [e]: 'cur', [l]: 'cur' } }), A.vars({ total: t })); } A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Binary search per end', 'k = 10', () => run([2, 1, 4, 3, 5], 10));
""",
        ),
        dict(
            name='Shrink while the score is too high',
            idea='All numbers are positive, so a shorter window always has a lower score.',
            approach=r"""
**Longest valid window for each end.** Add the number at the right end, then remove numbers on the left while the score is at least `k`. Every start inside the window gives a valid subarray with this end, so add the window length.

* Time: **O(n)** — each number enters and leaves at most once.
* Space: **O(1)**
""",
            code=r"""
class ScoreBelowK {
public:
    long long countSubarrays(const std::vector<int>& nums, long long k) {
        long long sum = 0, total = 0;
        for (int left = 0, right = 0; right < std::ssize(nums); ++right) {
            sum += nums[right];
            while (sum * (right - left + 1) >= k) sum -= nums[left++];
            total += right - left + 1;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, k) {
  let l = 0, s = 0, t = 0; const V = (r, c) => [A.arr('nums', a, { range: [l, r], hl: { [r]: c } }), A.vars({ sum: s, length: r - l + 1, score: s * (r - l + 1), total: t })]; A.step(`Scores must be below ${k}.`, A.arr('nums', a)); a.forEach((x, r) => { s += x; const o = s * (r - l + 1) < k; A.step(`Add ${x}: score ${s} · ${r - l + 1} = ${s * (r - l + 1)}${o ? '' : ', too high'}.`, V(r, o ? 'ok' : 'bad')); while (s * (r - l + 1) >= k) { s -= a[l++]; } const n = r - l + 1; t += n; A.step(o ? `${n} subarray${n > 1 ? 's end' : ' ends'} here.` : n ? `Shrink to score ${s} · ${n} = ${s * n}: ${n} subarray${n > 1 ? 's end' : ' ends'} here.` : `${x} alone is already too much.`, V(r, n ? 'ok' : 'bad')); }); A.step(`${t} subarrays.`, A.text('Result', t, 'ok'));
}
A.scenario('Window shrinks', 'k = 10', () => run([2, 1, 4, 3, 5], 10));
A.scenario('One number is too large', 'k = 12', () => run([2, 3, 15, 1, 1, 1], 12));
""",
        ),
    ],
)
