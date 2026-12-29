"""801. Minimum Swaps To Make Sequences Increasing"""

PROBLEM = dict(
    num=801,
    slug='minimum-swaps-to-make-sequences-increasing',
    title='Minimum Swaps To Make Sequences Increasing',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
One operation swaps `nums1[i]` with `nums2[i]`. Return the fewest operations that make both arrays strictly increasing (always possible).

**Example**
```
[1,3,5,4], [1,2,3,7]       → 1
[0,3,5,8,9], [2,1,4,6,9]   → 1
```

**Constraints**
* `2 <= n <= 10^5`
""",
    test=r"""
static SwapsForIncreasing solution;

TEST(examples) {
    expectEqual(1, solution.minSwap({1, 3, 5, 4}, {1, 2, 3, 7}));
    expectEqual(1, solution.minSwap({0, 3, 5, 8, 9}, {2, 1, 4, 6, 9}));
    expectEqual(0, solution.minSwap({1, 2}, {1, 2}));
}
""",
    versions=[
        dict(
            name='Try both choices',
            idea='Decide for each index whether to swap and follow all valid ways.',
            approach=r"""
**Recursion.** The last values of both arrays are passed on. At each index there are up to two valid choices.

* Time: **O(2^n)** — two choices per index.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class SwapsForIncreasing {
public:
    int minSwap(const std::vector<int>& nums1, const std::vector<int>& nums2) { return from(nums1, nums2, 0, -1, -1); }

private:
    int from(const std::vector<int>& a, const std::vector<int>& b, int i, int lastA, int lastB) {
        if (i == std::ssize(a)) return 0;
        int best = std::ssize(a) + 1;
        if (a[i] > lastA && b[i] > lastB) best = from(a, b, i + 1, a[i], b[i]);
        if (b[i] > lastA && a[i] > lastB) best = std::min(best, 1 + from(a, b, i + 1, b[i], a[i]));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, b) {
  const n = a.length, C = []; let m = Infinity; A.step('Decide for each index: – keep, ⇅ swap.', A.arr('nums1', a), A.arr('nums2', b)); (function f(i, p, q) { const x = a.map((v, j) => (j < C.length && C[j] === '⇅' ? b[j] : v)), y = b.map((v, j) => (j < C.length && C[j] === '⇅' ? a[j] : v)), k = C.filter(c => c === '⇅').length; if (i === n) { m = Math.min(m, k); A.step(`Valid with ${k} swap${k === 1 ? '' : 's'}.`, A.arr('nums1', x), A.arr('nums2', y), A.arr('choices', C, { hl: Object.fromEntries(C.map((_, j) => [j, 'ok'])) }), A.vars({ best: m })); return; } const o = [a[i] > p && b[i] > q, b[i] > p && a[i] > q]; if (!o[0] && !o[1]) { A.step(`Index ${i}: neither choice works.`, A.arr('nums1', x, { hl: { [i]: 'bad' } }), A.arr('nums2', y, { hl: { [i]: 'bad' } }), A.arr('choices', C)); return; } if (o[0]) { C.push('–'); f(i + 1, a[i], b[i]); C.pop(); } if (o[1]) { C.push('⇅'); f(i + 1, b[i], a[i]); C.pop(); } })(0, -1, -1); A.step(`${m} swap${m === 1 ? '' : 's'}.`, A.text('Result', m, 'ok'));
}
A.scenario('Swap at the end', '4 pairs', () => run([1, 3, 5, 4], [1, 2, 3, 7]));
""",
        ),
        dict(
            name='Swapped or not',
            idea='For each index, keep the lowest cost for both possibilities: kept and swapped.',
            approach=r"""
**Only the previous index matters.** If both arrays increase directly, index `i` must be treated like `i - 1`: both kept or both swapped. If they increase crosswise (`nums1[i] > nums2[i-1]` and `nums2[i] > nums1[i-1]`), exactly one of the two may be swapped. If both hold, take the cheaper way.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.
""",
            code=r"""
class SwapsForIncreasing {
public:
    int minSwap(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int keep = 0, swap = 1, n = std::ssize(nums1);
        for (int i = 1; i < n; ++i) {
            int nextKeep = n, nextSwap = n;
            if (nums1[i] > nums1[i - 1] && nums2[i] > nums2[i - 1]) {
                nextKeep = keep;
                nextSwap = swap + 1;
            }
            if (nums1[i] > nums2[i - 1] && nums2[i] > nums1[i - 1]) {
                nextKeep = std::min(nextKeep, swap);
                nextSwap = std::min(nextSwap, keep + 1);
            }
            keep = nextKeep;
            swap = nextSwap;
        }
        return std::min(keep, swap);
    }
};
""",
            trace=r"""
function run(a, b) {
  const n = a.length, F = x => (x >= n ? '∞' : x); let k = 0, s = 1; const V = (i, h) => [A.arr('nums1', a, { hl: { [i]: h, [i - 1]: 'sel' } }), A.arr('nums2', b, { hl: { [i]: h, [i - 1]: 'sel' } })]; A.step('Index 0: keeping costs 0, swapping 1.', V(0, 'cur'), A.vars({ keep: k, swap: s })); for (let i = 1; i < n; i++) { const d = a[i] > a[i - 1] && b[i] > b[i - 1], c = a[i] > b[i - 1] && b[i] > a[i - 1]; let p = n, q = n; if (d) { p = k; q = s + 1; } if (c) { p = Math.min(p, s); q = Math.min(q, k + 1); } k = p; s = q; A.step(`Index ${i}: ${d && c ? 'increasing directly and crosswise, any choice works' : d ? 'only directly, treat it like the one before' : 'only crosswise, exactly one of both is swapped'}.`, V(i, 'cur'), A.vars({ keep: F(k), swap: F(s) })); } A.step(`${Math.min(k, s)} swap${Math.min(k, s) === 1 ? '' : 's'}.`, A.text('Result', Math.min(k, s), 'ok'));
}
A.scenario('Swap at the end', '4 pairs', () => run([1, 3, 5, 4], [1, 2, 3, 7]));
A.scenario('Swap at the start', '5 pairs', () => run([0, 3, 5, 8, 9], [2, 1, 4, 6, 9]));
""",
        ),
    ],
)
