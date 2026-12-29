"""689. Maximum Sum of 3 Non-Overlapping Subarrays"""

PROBLEM = dict(
    num=689,
    slug='maximum-sum-of-3-non-overlapping-subarrays',
    title='Maximum Sum of 3 Non-Overlapping Subarrays',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
Find three non-overlapping subarrays of length `k` with the largest total sum and return their start indices. For equal sums, return the lexicographically smallest answer.

**Example**
```
[1,2,1,2,6,7,5,1], k = 2   → [0,3,5]
[1,2,1,2,1,2,1,2,1], k = 2 → [0,2,4]
```

**Constraints**
* `1 <= k <= n / 3`
""",
    test=r"""
static ThreeSubarrays solution;

TEST(examples) {
    expectEqual({0, 3, 5}, solution.maxSumOfThreeSubarrays({1, 2, 1, 2, 6, 7, 5, 1}, 2));
    expectEqual({0, 2, 4}, solution.maxSumOfThreeSubarrays({1, 2, 1, 2, 1, 2, 1, 2, 1}, 2));
    expectEqual({1, 3, 4}, solution.maxSumOfThreeSubarrays({1, 9, 2, 8, 7}, 1));
}
""",
    versions=[
        dict(
            name='Best window on the left and right',
            idea='Fix the middle window and look up the best one on each side.',
            approach=r"""
**Prefix and suffix tables.** First compute all window sums. `left[i]` is the start of the best window among `0..i`, `right[i]` the one among `i..`. For every middle start `m`, combine `left[m - k]`, `m` and `right[m + k]`. In case of ties, prefer the smaller index.

* Time: **O(n)** — four passes.
* Space: **O(n)** — sums and two tables.
""",
            code=r"""
class ThreeSubarrays {
public:
    std::vector<int> maxSumOfThreeSubarrays(const std::vector<int>& nums, int k) {
        int w = std::ssize(nums) - k + 1, sum = 0;
        std::vector<int> sums(w), left(w), right(w);
        for (int i = 0; i < std::ssize(nums); ++i) {
            sum += nums[i];
            if (i >= k) sum -= nums[i - k];
            if (i >= k - 1) sums[i - k + 1] = sum;
        }
        for (int i = 1; i < w; ++i) left[i] = sums[i] > sums[left[i - 1]] ? i : left[i - 1];
        right[w - 1] = w - 1;
        for (int i = w - 2; i >= 0; --i) right[i] = sums[i] >= sums[right[i + 1]] ? i : right[i + 1];
        std::vector<int> best;
        int most = 0;
        for (int m = k; m + k < w; ++m) {
            int l = left[m - k], r = right[m + k], total = sums[l] + sums[m] + sums[r];
            if (total <= most) continue;
            most = total;
            best = {l, m, r};
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, k) {
  const w = n.length - k + 1, S = [...Array(w).keys()].map(i => n.slice(i, i + k).reduce((x, y) => x + y)), L = [0], R = []; A.step(`Compute the sum of every window of length ${k}.`, A.arr('nums', n), A.arr('window sum by start', S)); for (let i = 1; i < w; i++) L[i] = S[i] > S[L[i - 1]] ? i : L[i - 1]; A.step('Best start up to each position.', A.arr('window sum by start', S), A.arr('left', L)); R[w - 1] = w - 1; for (let i = w - 2; i >= 0; i--) R[i] = S[i] >= S[R[i + 1]] ? i : R[i + 1]; A.step('Best start from each position on.', A.arr('window sum by start', S), A.arr('right', R)); let b = 0, q; for (let m = k; m + k < w; m++) { const l = L[m - k], r = R[m + k], t = S[l] + S[m] + S[r], z = t > b; if (z) { b = t; q = [l, m, r]; } A.step(`Middle ${m}: ${S[l]} + ${S[m]} + ${S[r]} = ${t}${z ? ', best so far' : ''}.`, A.arr('window sum by start', S, { hl: { [l]: 'alt', [r]: 'sel', [m]: z ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Start indices ${q.join(', ')}.`, A.arr('Result', q));
}
A.scenario('Large values in the middle', 'k = 2', () => run([1, 2, 1, 2, 6, 7, 5, 1], 2));
""",
        ),
        dict(
            name='Three windows side by side',
            idea='Slide three neighbouring windows and remember the best one, best two and best three.',
            approach=r"""
**Best so far in three stages.** Window A runs at the front, B directly behind, C behind B. At each step: update the best single window with A, the best pair with `best single + B`, and the best triple with `best pair + C`. Strict comparisons keep the earliest indices in case of ties.

* Time: **O(n)** — one pass, three window sums.
* Space: **O(1)**
""",
            code=r"""
class ThreeSubarrays {
public:
    std::vector<int> maxSumOfThreeSubarrays(const std::vector<int>& nums, int k) {
        int a = 0, b = 0, c = 0, one = 0, two = 0, three = 0;
        std::vector<int> first = {0};
        std::vector<int> pair = {0, k};
        std::vector<int> all = {0, k, 2 * k};
        for (int i = 0; i + 2 * k < std::ssize(nums); ++i) {
            a += nums[i];
            b += nums[i + k];
            c += nums[i + 2 * k];
            if (i < k - 1) continue;
            int s = i - k + 1;
            if (a > one) {
                one = a;
                first = {s};
            }
            if (one + b > two) {
                two = one + b;
                pair = {first[0], s + k};
            }
            if (two + c > three) {
                three = two + c;
                all = {pair[0], pair[1], s + 2 * k};
            }
            a -= nums[s];
            b -= nums[s + k];
            c -= nums[s + 2 * k];
        }
        return all;
    }
};
""",
            trace=r"""
function run(n, k) {
  const S = i => n.slice(i, i + k).reduce((x, y) => x + y, 0); let o = 0, t = 0, r = 0, f = [], p = [], q = []; A.step(`Three windows of length ${k} start side by side.`, A.arr('nums', n)); for (let s = 0; s + 3 * k <= n.length; s++) { const a = S(s), b = S(s + k), c = S(s + 2 * k), u = []; if (a > o) { o = a; f = [s]; u.push('single'); } if (o + b > t) { t = o + b; p = [f[0], s + k]; u.push('pair'); } if (t + c > r) { r = t + c; q = [...p, s + 2 * k]; u.push('triple'); } const h = {}; for (let j = 0; j < k; j++) { h[s + j] = 'cur'; h[s + k + j] = 'alt'; h[s + 2 * k + j] = 'sel'; } A.step(`Sums ${a}, ${b}, ${c}. ${u.length ? `New best ${u.join(', ')}.` : 'Nothing is better.'}`, A.arr('nums', n, { hl: h }), A.vars({ 'best single': `${o} at ${f}`, 'best pair': `${t} at ${p.join(', ')}`, 'best triple': `${r} at ${q.join(', ')}` })); } A.step(`Largest sum: ${r}.`, A.arr('nums', n, { hl: Object.fromEntries(q.flatMap(s => [...Array(k).keys()].map(j => [s + j, 'ok']))) })); A.step(`Start indices ${q.join(', ')}.`, A.arr('Result', q));
}
A.scenario('Large values in the middle', 'k = 2', () => run([1, 2, 1, 2, 6, 7, 5, 1], 2));
A.scenario('Many equal sums', 'k = 2', () => run([1, 2, 1, 2, 1, 2, 1, 2, 1], 2));
""",
        ),
    ],
)
