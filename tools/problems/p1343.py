"""1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold"""

PROBLEM = dict(
    num=1343,
    slug='number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold',
    title='Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the number of subarrays of length `k` whose average is at least `threshold`.

**Example**
```
[2,2,2,2,5,5,5,8], k = 3, threshold = 4          → 3
[11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5 → 6
```

**Constraints**
* `1 <= k <= arr.length <= 10^5`
""",
    test=r"""
static SubarraysAboveAverage solution;

TEST(examples) {
    expectEqual(3, solution.numOfSubarrays({2, 2, 2, 2, 5, 5, 5, 8}, 3, 4));
    expectEqual(6, solution.numOfSubarrays({11, 13, 17, 23, 29, 31, 7, 5, 2, 3}, 3, 5));
    expectEqual(1, solution.numOfSubarrays({7}, 1, 7));
}
""",
    versions=[
        dict(
            name='Add up each window',
            idea='Compute every sum from scratch.',
            approach=r"""
**Brute force.** `k` additions for each start.

* Time: **O(n · k)** — each window is added up.
* Space: **O(1)**
""",
            code=r"""
class SubarraysAboveAverage {
public:
    int numOfSubarrays(const std::vector<int>& arr, int k, int threshold) {
        int count = 0;
        for (int i = 0; i + k <= std::ssize(arr); ++i) {
            int sum = 0;
            for (int j = i; j < i + k; ++j) sum += arr[j];
            if (sum >= k * threshold) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k, t) {
  let c = 0; A.step(`Add up ${k} elements from each start.`, A.arr('arr', a)); for (let i = 0; i + k <= a.length; i++) { const w = a.slice(i, i + k), s = w.reduce((x, y) => x + y), o = s >= k * t; if (o) c++; A.step(`${w.join(' + ')} = ${s}, average ${(s / k).toFixed(2)}.`, A.arr('arr', a, { hl: Object.fromEntries(w.map((_, j) => [i + j, o ? 'ok' : 'bad'])) }), A.vars({ count: c })); } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Falling values', 'k = 2, threshold 6', () => run([9, 7, 6, 5, 7, 2], 2, 6));
""",
        ),
        dict(
            name='Prefix sums',
            idea='Compute each window sum as a difference of two prefix sums.',
            approach=r"""
**Differences.** With `prefix[i]` as the sum of the first `i` elements, a window ending before `i` has the sum `prefix[i] - prefix[i - k]`.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the prefix sums.
""",
            code=r"""
class SubarraysAboveAverage {
public:
    int numOfSubarrays(const std::vector<int>& arr, int k, int threshold) {
        std::vector<int> prefix(arr.size() + 1);
        for (int i = 0; i < std::ssize(arr); ++i) prefix[i + 1] = prefix[i] + arr[i];
        int count = 0;
        for (int i = k; i <= std::ssize(arr); ++i)
            if (prefix[i] - prefix[i - k] >= k * threshold) ++count;
        return count;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, k, t) {
  const p = [0]; a.forEach(x => p.push(p.at(-1) + x)); let c = 0; A.step('Compute the prefix sums.', A.arr('arr', a), A.arr('prefix', p)); for (let i = k; i <= a.length; i++) { const s = p[i] - p[i - k], o = s >= k * t; if (o) c++; A.step(`${p[i]} − ${p[i - k]} = ${s}: ${o ? 'at least' : 'less than'} ${k * t}.`, A.arr('arr', a, { range: [i - k, i - 1] }), A.arr('prefix', p, { hl: { [i]: o ? 'ok' : 'bad', [i - k]: 'alt' } }), A.vars({ count: c })); } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Falling values', 'k = 2, threshold 6', () => run([9, 7, 6, 5, 7, 2], 2, 6));
""",
        ),
        dict(
            name='Compare sums, not averages',
            idea='An average of at least the threshold means a sum of at least k times the threshold.',
            approach=r"""
**Fixed window.** Start with the sum lowered by `k · threshold`; a window counts if this value is not negative. Moving the window adds one element and removes one.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SubarraysAboveAverage {
public:
    int numOfSubarrays(const std::vector<int>& arr, int k, int threshold) {
        int sum = -k * threshold, count = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            sum += arr[i];
            if (i >= k) sum -= arr[i - k];
            if (i >= k - 1 && sum >= 0) ++count;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a, k, t) {
  let s = 0, c = 0; A.step(`The sum of ${k} elements must be at least ${k} × ${t} = ${k * t}.`, A.arr('arr', a)); a.forEach((x, i) => { s += x; if (i >= k) s -= a[i - k]; if (i < k - 1) return; const o = s >= k * t; if (o) c++; A.step(`Sum ${s}: ${o ? 'enough' : 'too small'}.`, A.arr('arr', a, { range: [i - k + 1, i], hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ sum: s, count: c })); }); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Large values at the end', 'k = 3, threshold 4', () => run([2, 2, 2, 2, 5, 5, 5, 8], 3, 4));
A.scenario('Falling values', 'k = 2, threshold 6', () => run([9, 7, 6, 5, 7, 2], 2, 6));
""",
        ),
    ],
)
