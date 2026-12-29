"""2542. Maximum Subsequence Score"""

PROBLEM = dict(
    num=2542,
    slug='maximum-subsequence-score',
    title='Maximum Subsequence Score',
    diff='Medium',
    topic='Heap',
    spec=r"""
Choose `k` indices. The score is `(sum of chosen nums1) × (minimum of chosen nums2)`. Return the maximum score.

**Example**
```
nums1 = [1,3,3,2], nums2 = [2,1,3,4], k = 3 → 12
nums1 = [4,2,3,1,1], nums2 = [7,5,10,9,6], k = 1 → 30
```

**Constraints**
* `1 <= k <= n <= 10^5`
""",
    test=r"""
static MaximumSubsequenceScore solution;

TEST(examples) {
    expectEqual(12, solution.maxScore({1, 3, 3, 2}, {2, 1, 3, 4}, 3));
    expectEqual(30, solution.maxScore({4, 2, 3, 1, 1}, {7, 5, 10, 9, 6}, 1));
}
""",
    versions=[
        dict(
            name='Try all selections',
            idea='Take or leave each index until k are chosen.',
            approach=r"""
**Brute force.** The sum and the minimum are carried along, so each complete selection is evaluated immediately.

* Time: **O(2ⁿ)** — two choices per index.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MaximumSubsequenceScore {
public:
    long long maxScore(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        return best(nums1, nums2, 0, k, 0, INT_MAX);
    }

private:
    long long best(const std::vector<int>& a, const std::vector<int>& b, int i, int left, long long sum, int least) {
        if (left == 0) return sum * least;
        if (i == std::ssize(a)) return -1;
        long long take = best(a, b, i + 1, left - 1, sum + a[i], std::min(least, b[i]));
        return std::max(take, best(a, b, i + 1, left, sum, least));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, b, k) {
  let m = -1; A.step(`Select ${k} place${k > 1 ? 's' : ''}.`, A.arr('nums1', a), A.arr('nums2', b)); const f = (i, P) => { if (P.length === k) { const s = P.reduce((x, j) => x + a[j], 0), l = Math.min(...P.map(j => b[j])), n = s * l > m; if (n) m = s * l; A.step(`${k > 1 ? `(${P.map(j => a[j]).join(' + ')})` : s} · ${l} = ${s * l}${n ? ', the best so far' : ''}.`, A.arr('nums1', a, { hl: Object.fromEntries(P.map(j => [j, n ? 'ok' : 'sel'])) }), A.arr('nums2', b, { hl: Object.fromEntries(P.map(j => [j, b[j] === l ? 'cur' : 'sel'])) }), A.vars({ best: m })); return; } if (i === a.length) return; f(i + 1, [...P, i]); f(i + 1, P); }; f(0, []); A.step(`${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three of four', '[1,3,3,2] and [2,1,3,4]', () => run([1, 3, 3, 2], [2, 1, 3, 4], 3));
A.scenario('One of five', '[4,2,3,1,1] and [7,5,10,9,6]', () => run([4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1));
""",
        ),
        dict(
            name='Sort by nums2 + min-heap of nums1',
            idea='Fix the minimum of nums2 by sorting it in descending order; keep the k largest nums1 values seen so far in a min-heap.',
            approach=r"""
**Enumerate the minimum.** Sort index pairs by `nums2` descending. When we reach pair `i`, its `nums2` is the smallest so far, so it can be
the minimum; pair it with the `k - 1` largest `nums1` values from earlier pairs, maintained in a min-heap with a running sum (in a `long long`).

* Time: **O(n log n)** — sorting plus heap operations.
* Space: **O(n)** — the sorted indices and the heap.
""",
            code=r"""
class MaximumSubsequenceScore {
public:
    long long maxScore(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        int n = std::ssize(nums1);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums2[b] < nums2[a]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> heap;
        long long sum = 0, best = 0;
        for (int i : order) {
            heap.push(nums1[i]);
            sum += nums1[i];
            if (std::ssize(heap) > k) {
                sum -= heap.top();
                heap.pop();
            }
            if (std::ssize(heap) == k) best = std::max(best, sum * nums2[i]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, b, k) {
  const ord = a.map((_, i) => i).sort((x, y) => b[y] - b[x]), heap = []; let sum = 0, best = 0;
  A.step(`Sort the pairs by nums2, largest first. Each pair in turn can be the one setting the minimum.`, A.arr('nums2 (sorted desc)', ord.map(i => b[i])), A.arr('nums1 (same order)', ord.map(i => a[i])));
  ord.forEach((i, t) => {
    heap.push(a[i]); sum += a[i]; heap.sort((x, y) => x - y);
    let dropped = null; if (heap.length > k) { dropped = heap.shift(); sum -= dropped; }
    const score = heap.length === k ? sum * b[i] : null; if (score !== null) best = Math.max(best, score);
    A.step(`Minimum nums2 = ${b[i]}. Keep the ${k} largest nums1 values so far${dropped !== null ? ` (drop ${dropped})` : ''}: sum ${sum}.${score !== null ? ` Score ${sum} × ${b[i]} = ${score}.` : ''}`, A.arr('nums2 (sorted desc)', ord.map(j => b[j]), { hl: { [t]: 'cur' } }), A.arr(`min-heap (k = ${k})`, heap), A.vars({ sum, best }));
  });
  A.step(`Maximum score: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('k = 3', 'nums1 = [1,3,3,2], nums2 = [2,1,3,4]', () => run([1, 3, 3, 2], [2, 1, 3, 4], 3));
""",
        ),
    ],
)
