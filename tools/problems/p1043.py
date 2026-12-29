"""1043. Partition Array for Maximum Sum"""

PROBLEM = dict(
    num=1043,
    slug='partition-array-for-maximum-sum',
    title='Partition Array for Maximum Sum',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Divide `arr` into consecutive parts of length at most `k`; every element becomes the maximum of its part. Return the largest possible sum.

**Example**
```
[1,15,7,9,2,5,10], k = 3 → 84   (15,15,15,9,10,10,10)
[1], k = 1               → 1
```

**Constraints**
* `1 <= k <= n <= 500`
""",
    test=r"""
static PartitionForMaximumSum solution;

TEST(examples) {
    expectEqual(84, solution.maxSumAfterPartitioning({1, 15, 7, 9, 2, 5, 10}, 3));
    expectEqual(83, solution.maxSumAfterPartitioning({1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3}, 4));
    expectEqual(1, solution.maxSumAfterPartitioning({1}, 1));
}
""",
    versions=[
        dict(
            name='Try every division',
            idea='Choose the length of the first part and solve the rest recursively.',
            approach=r"""
**Plain recursion.** The same rest is solved again and again; storing these results leads to the DP.

* Time: **O(2^n)** — up to `2^(n-1)` divisions if `k` is large.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class PartitionForMaximumSum {
public:
    int maxSumAfterPartitioning(const std::vector<int>& arr, int k) { return best(arr, k, 0); }

private:
    int best(const std::vector<int>& arr, int k, int from) {
        int max = 0, result = 0;
        for (int to = from; to < std::min(static_cast<int>(arr.size()), from + k); ++to) {
            max = std::max(max, arr[to]);
            result = std::max(result, max * (to - from + 1) + best(arr, k, to + 1));
        }
        return result;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, k) {
  let c = 0; A.step('Try every length for the first part.', A.arr('arr', a), A.vars({ k })); const f = s => { if (s === a.length) return 0; let m = 0, r = 0, w = s; for (let t = s; t < Math.min(a.length, s + k); t++) { m = Math.max(m, a[t]); const x = m * (t - s + 1) + f(t + 1); if (x > r) { r = x; w = t; } } c++; A.step(`From index ${s}: the best is ${r} with the first part ${a.slice(s, w + 1).join(', ')}.`, A.arr('arr', a, { range: [s, a.length - 1], hl: Object.fromEntries([...Array(w - s + 1).keys()].map(j => [s + j, 'ok'])) }), A.vars({ 'solved parts': c })); return r; }; const r = f(0); A.step(`Largest sum: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Pairs at most', 'k = 2', () => run([4, 1, 6, 3, 8], 2));
""",
        ),
        dict(
            name='DP over the last part',
            idea='The best sum of a prefix ends with a part of length 1 to k.',
            approach=r"""
**Prefix DP.** `best[i]` is the result for the first `i` elements. Try each length of the last part while keeping its maximum: `best[i - length] + max · length`.

* Time: **O(n · k)** — `k` lengths per prefix.
* Space: **O(n)** — one value per prefix.
""",
            code=r"""
class PartitionForMaximumSum {
public:
    int maxSumAfterPartitioning(const std::vector<int>& arr, int k) {
        std::vector<int> best(arr.size() + 1);
        for (int i = 1; i <= std::ssize(arr); ++i) {
            int max = 0;
            for (int length = 1; length <= std::min(k, i); ++length) {
                max = std::max(max, arr[i - length]);
                best[i] = std::max(best[i], best[i - length] + max * length);
            }
        }
        return best[std::ssize(arr)];
    }
};
""",
            trace=r"""
function run(a, k) {
  const b = [0]; A.step('best[i]: result for the first i elements.', A.arr('arr', a), A.arr('best', b)); for (let i = 1; i <= a.length; i++) { let m = 0, v = 0, w = 1; const t = []; for (let l = 1; l <= Math.min(k, i); l++) { m = Math.max(m, a[i - l]); const x = b[i - l] + m * l; t.push(`${b[i - l]} + ${l} × ${m} = ${x}`); if (x > v) { v = x; w = l; } } b[i] = v; A.step(`First ${i}: ${t.join('; ')}.`, A.arr('arr', a, { range: [i - w, i - 1], hl: Object.fromEntries([...Array(w).keys()].map(j => [i - w + j, 'ok'])) }), A.arr('best', b, { hl: { [i]: 'ok', [i - w]: 'alt' } })); } A.step(`Largest sum: ${b.at(-1)}.`, A.text('Result', b.at(-1), 'ok'));
}
A.scenario('Seven numbers', 'k = 3', () => run([1, 15, 7, 9, 2, 5, 10], 3));
A.scenario('Pairs at most', 'k = 2', () => run([4, 1, 6, 3, 8], 2));
""",
        ),
    ],
)
