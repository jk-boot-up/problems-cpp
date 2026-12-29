"""2530. Maximal Score After Applying K Operations"""

PROBLEM = dict(
    num=2530,
    slug='maximal-score-after-applying-k-operations',
    title='Maximal Score After Applying K Operations',
    diff='Medium',
    topic='Heap',
    spec=r"""
One operation chooses a number `x`, adds it to the score and replaces it by `ceil(x / 3)`. Return the largest score after exactly `k` operations.

**Example**
```
[10,10,10,10,10], k = 5 → 50
[1,10,3,3,3], k = 3     → 17   (10 + 4 + 3)
```

**Constraints**
* up to `10^5` numbers and operations, values up to `10^9`
""",
    test=r"""
static ScoreAfterOperations solution;

TEST(examples) {
    expectEqual(50LL, solution.maxKelements({10, 10, 10, 10, 10}, 5));
    expectEqual(17LL, solution.maxKelements({1, 10, 3, 3, 3}, 3));
    expectEqual(7LL, solution.maxKelements({4}, 3));
}
""",
    versions=[
        dict(
            name='Search the maximum',
            idea='Look through the whole array for each operation.',
            approach=r"""
**Without a heap.** The same greedy choice with a linear search; the array is changed.

* Time: **O(n · k)** — one pass per operation.
* Space: **O(1)**
""",
            code=r"""
class ScoreAfterOperations {
public:
    long long maxKelements(std::vector<int> nums, int k) {
        long long score = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < std::ssize(nums); ++i)
                if (nums[i] > nums[best]) best = i;
            score += nums[best];
            nums[best] = (nums[best] + 2) / 3;
        }
        return score;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  a = a.slice(); let s = 0; A.step('Search the largest number in each round.', A.arr('nums', a)); for (let i = 1; i <= k; i++) { const b = a.indexOf(Math.max(...a)), x = a[b]; s += x; a[b] = Math.floor((x + 2) / 3); A.step(`The largest is ${x} at index ${b}. Replace it by ${a[b]}.`, A.arr('nums', a, { hl: { [b]: 'ok' } }), A.vars({ operation: i, score: s })); } A.step(`Score ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One large number', 'k = 3', () => run([1, 10, 3, 3, 3], 3));
""",
        ),
        dict(
            name='Always take the maximum',
            idea='A max-heap returns the largest number and takes back a third of it.',
            approach=r"""
**Greedy.** Taking the largest number now is never worse, since a smaller one stays available. `ceil(x / 3)` is `(x + 2) / 3` with whole numbers.

* Time: **O(n + k log n)** — one removal and one insertion per operation.
* Space: **O(n)** — the heap.
""",
            code=r"""
class ScoreAfterOperations {
public:
    long long maxKelements(const std::vector<int>& nums, int k) {
        std::priority_queue<int> heap;
        for (int x : nums) heap.push(x);
        long long score = 0;
        while (k-- > 0) {
            int x = heap.top();
            heap.pop();
            score += x;
            heap.push((x + 2) / 3);
        }
        return score;
    }
};
""",
            trace=r"""
function run(a, k) {
  const H = a.slice().sort((x, y) => y - x); let s = 0; A.step('Put all numbers into a max-heap.', A.arr('heap', H, { noIdx: true })); for (let i = 1; i <= k; i++) { const x = H.shift(), y = Math.floor((x + 2) / 3); s += x; H.push(y); H.sort((p, q) => q - p); A.step(`Take ${x}, put back ${y}.`, A.arr('heap', H, { noIdx: true, hl: { [H.indexOf(y)]: 'ok' } }), A.vars({ operation: i, score: s })); } A.step(`Score ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One large number', 'k = 3', () => run([1, 10, 3, 3, 3], 3));
A.scenario('Several rounds', 'k = 6', () => run([30, 14, 9], 6));
""",
        ),
    ],
)
