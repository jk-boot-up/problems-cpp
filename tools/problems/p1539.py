"""1539. Kth Missing Positive Number"""

PROBLEM = dict(
    num=1539,
    slug='kth-missing-positive-number',
    title='Kth Missing Positive Number',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Given a strictly increasing array of positive integers and `k`, return the `k`-th positive integer missing from the array.

**Example**
```
arr = [2,3,4,7,11], k = 5 → 9    (missing: 1,5,6,8,9,…)
arr = [1,2,3,4],    k = 2 → 6
```

**Constraints**
* `1 <= arr.length <= 1000`, `1 <= arr[i], k <= 1000`
""",
    test=r"""
static KthMissingPositive solution;

TEST(examples) {
    expectEqual(9, solution.findKthPositive({2, 3, 4, 7, 11}, 5));
    expectEqual(6, solution.findKthPositive({1, 2, 3, 4}, 2));
    expectEqual(1, solution.findKthPositive({5}, 1));
    expectEqual(6, solution.findKthPositive({5}, 5));
}
""",
    versions=[
        dict(
            name='Push the answer up',
            idea='Every number that is not larger than k moves the answer by one.',
            approach=r"""
**One pass.** Without the array, the answer would be `k`. Each array number up to the current answer occupies a place, so the answer grows by 1. At the first larger number, the search is over.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class KthMissingPositive {
public:
    int findKthPositive(const std::vector<int>& arr, int k) {
        for (int x : arr) {
            if (x > k) break;
            ++k;
        }
        return k;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, k) {
  A.step(`Without the array, the answer would be ${k}.`, A.arr('arr', a), A.vars({ answer: k })); for (let i = 0; i < a.length; i++) { const o = a[i] <= k; if (o) k++; A.step(o ? `${a[i]} occupies a place: the answer moves to ${k}.` : `${a[i]} is larger than ${k}: it changes nothing any more.`, A.arr('arr', a, { hl: { [i]: o ? 'cur' : 'bad' } }), A.vars({ answer: k })); if (!o) break; } A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Inside of the array', '[2,3,4,7,11], k = 5', () => run([2, 3, 4, 7, 11], 5));
A.scenario('Behind the array', '[1,2,3,4], k = 2', () => run([1, 2, 3, 4], 2));
""",
        ),
        dict(
            name='Binary search on missing counts',
            idea='arr[i] − (i + 1) counts the positives missing before arr[i]; binary search where that count reaches k.',
            approach=r"""
**Missing counter.** Before `arr[i]` there are `arr[i] - (i + 1)` missing positives, and this count never decreases. Binary search for the
first index `lo` whose count is at least `k`. Exactly `lo` array values are below the answer, so the answer is `lo + k`.

* Time: **O(log n)** — every step halves the range.
* Space: **O(1)**.
""",
            code=r"""
class KthMissingPositive {
public:
    int findKthPositive(const std::vector<int>& arr, int k) {
        int lo = 0, hi = std::ssize(arr);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (arr[mid] - mid - 1 < k) lo = mid + 1;
            else hi = mid;
        }
        return lo + k;
    }
};
""",
            trace=r"""
function run(arr, k) {
  const miss = arr.map((v, i) => v - i - 1); let lo = 0, hi = arr.length;
  A.step(`missing[i] = arr[i] − (i + 1): how many positives are missing before arr[i]. Find where it reaches ${k}.`, A.arr('arr', arr), A.arr('missing before', miss));
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    A.step(`mid = ${mid}: ${miss[mid]} missing before ${arr[mid]}, ${miss[mid] < k ? `fewer than ${k}, go right` : `at least ${k}, go left`}.`, A.arr('missing before', miss, { range: [lo, hi - 1], ptr: { [mid]: 'mid' } }), A.vars({ lo, hi }));
    if (miss[mid] < k) lo = mid + 1; else hi = mid;
  }
  A.step(`${lo} array value${lo === 1 ? ' is' : 's are'} below the answer, so it is ${lo} + ${k} = ${lo + k}.`, A.text('Result', lo + k, 'ok'));
}
A.scenario('Example', '[2,3,4,7,11], k = 5', () => run([2, 3, 4, 7, 11], 5));
""",
        ),
    ],
)
