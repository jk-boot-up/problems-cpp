"""2866. Beautiful Towers II"""

PROBLEM = dict(
    num=2866,
    slug='beautiful-towers-ii',
    title='Beautiful Towers II',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
Build `n` towers with heights between 1 and `maxHeights[i]`. They must form a mountain: never falling up to a peak, never rising after it. Return the largest possible sum of heights.

**Example**
```
[5,3,4,1,1]   → 13   (5,3,3,1,1)
[6,5,3,9,2,7] → 22   (3,3,3,9,2,2)
[3,2,5,5,2,3] → 18   (2,2,5,5,2,2)
```

**Constraints**
* up to `10^5` towers, heights up to `10^9`
""",
    test=r"""
static BeautifulTowers solution;

TEST(examples) {
    expectEqual(13LL, solution.maximumSumOfHeights({5, 3, 4, 1, 1}));
    expectEqual(22LL, solution.maximumSumOfHeights({6, 5, 3, 9, 2, 7}));
    expectEqual(18LL, solution.maximumSumOfHeights({3, 2, 5, 5, 2, 3}));
    expectEqual(3000000000LL, solution.maximumSumOfHeights({1000000000, 1000000000, 1000000000}));
}
""",
    versions=[
        dict(
            name='Try every peak',
            idea='Go down from each possible peak to both sides.',
            approach=r"""
**Brute force.** For a fixed peak, every tower gets the smallest limit between itself and the peak.

* Time: **O(n²)** — `n` peaks with `n` towers each.
* Space: **O(1)**
""",
            code=r"""
class BeautifulTowers {
public:
    long long maximumSumOfHeights(const std::vector<int>& maxHeights) {
        int n = std::ssize(maxHeights);
        long long best = 0;
        for (int peak = 0; peak < n; ++peak) {
            long long sum = maxHeights[peak];
            for (int i = peak - 1, h = maxHeights[peak]; i >= 0; --i) sum += h = std::min(h, maxHeights[i]);
            for (int i = peak + 1, h = maxHeights[peak]; i < n; ++i) sum += h = std::min(h, maxHeights[i]);
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(h) {
  let b = 0; A.step('Try each tower as the peak.', A.arr('max heights', h)); h.forEach((x, p) => { const H = h.slice(); for (let i = p - 1; i >= 0; i--) H[i] = Math.min(h[i], H[i + 1]); for (let i = p + 1; i < h.length; i++) H[i] = Math.min(h[i], H[i - 1]); const s = H.reduce((a, c) => a + c); b = Math.max(b, s); A.step(`Peak ${p}: sum ${s}.`, A.arr('max heights', h, { hl: { [p]: 'cur' } }), A.arr('towers', H, { hl: { [p]: s === b ? 'ok' : 'cur' } }), A.vars({ best: b })); }); A.step(`Best sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('High peak in the middle', '6 towers', () => run([6, 5, 3, 9, 2, 7]));
""",
        ),
        dict(
            name='Best slope from both sides',
            idea='Compute the best rising part for every peak from the left and from the right.',
            approach=r"""
**Monotonic stack.** With the peak at `i`, all towers to the left up to the last lower one have height `h[i]`; from there on, the best slope of that lower tower is already known. The stack finds the last lower tower. Do the same from the right and add both, minus the peak that is counted twice.

* Time: **O(n)** — every index is pushed and popped once per direction.
* Space: **O(n)** — stack and sums.
""",
            code=r"""
class BeautifulTowers {
public:
    long long maximumSumOfHeights(const std::vector<int>& maxHeights) {
        int n = std::ssize(maxHeights);
        std::vector<long long> left = slopes(maxHeights), right = slopes({maxHeights.rbegin(), maxHeights.rend()});
        long long best = 0;
        for (int i = 0; i < n; ++i) best = std::max(best, left[i] + right[n - 1 - i] - maxHeights[i]);
        return best;
    }

private:
    /** sum[i]: the largest sum of a slope that rises from the left end up to tower i. */
    std::vector<long long> slopes(const std::vector<int>& h) {
        int n = std::ssize(h);
        std::vector<long long> sum(n);
        std::stack<int> stack;
        for (int i = 0; i < n; ++i) {
            while (!stack.empty() && h[stack.top()] >= h[i]) stack.pop();
            int lower = stack.empty() ? -1 : stack.top();
            sum[i] = static_cast<long long>(i - lower) * h[i] + (lower < 0 ? 0 : sum[lower]);
            stack.push(i);
        }
        return sum;
    }
};
""",
            trace=r"""
function run(h) {
  const n = h.length, L = h.map(() => ''), R = h.map(() => ''); A.step('How much is possible up to each peak, seen from the left?', A.arr('max heights', h)); const f = (S, d) => { const s = []; for (let q = 0; q < n; q++) { const i = d > 0 ? q : n - 1 - q; while (s.length && h[s.at(-1)] >= h[i]) s.pop(); const l = s.length ? s.at(-1) : d > 0 ? -1 : n, w = Math.abs(i - l); S[i] = w * h[i] + (s.length ? S[l] : 0); A.step(`Peak ${i} from the ${d > 0 ? 'left' : 'right'}: ${w} tower${w > 1 ? 's' : ''} of height ${h[i]}${s.length ? ` plus ${S[l]} from index ${l}` : ''} = ${S[i]}.`, A.arr('max heights', h, { hl: { [i]: 'cur', ...(s.length ? { [l]: 'ok' } : {}) } }), A.arr('from the left', L), A.arr('from the right', R)); s.push(i); } }; f(L, 1); f(R, -1); const T = h.map((x, i) => L[i] + R[i] - x), b = Math.max(...T), p = T.indexOf(b), H = h.slice(); for (let i = p - 1; i >= 0; i--) H[i] = Math.min(h[i], H[i + 1]); for (let i = p + 1; i < n; i++) H[i] = Math.min(h[i], H[i - 1]); A.step('Left + right − peak for every index.', A.arr('total', T, { hl: { [p]: 'ok' } })); A.step(`Peak ${p} is best: ${b}.`, A.arr('towers', H, { hl: { [p]: 'ok' } }), A.text('Result', b, 'ok'));
}
A.scenario('High peak in the middle', '6 towers', () => run([6, 5, 3, 9, 2, 7]));
A.scenario('Flat top', '6 towers', () => run([3, 2, 5, 5, 2, 3]));
""",
        ),
    ],
)
