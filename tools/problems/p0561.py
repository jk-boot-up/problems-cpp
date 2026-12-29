"""561. Array Partition"""

PROBLEM = dict(
    num=561,
    slug='array-partition',
    title='Array Partition',
    diff='Easy',
    topic='Greedy',
    spec=r"""
Group `2n` integers into `n` pairs to maximize the sum of `min(a, b)` over all pairs. Return that sum.

**Example**
```
[1,4,3,2] → 4 ((1,2), (3,4)),   [6,2,6,5,1,2] → 9
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static ArrayPartition solution;

TEST(examples) {
    expectEqual(4, solution.arrayPairSum({1, 4, 3, 2}));
    expectEqual(9, solution.arrayPairSum({6, 2, 6, 5, 1, 2}));
}
""",
    versions=[
        dict(
            name='Sort and take every other',
            idea='Sort and pair neighbours; the sum of every other element (the smaller of each pair) is maximal.',
            approach=r"""
**Pair neighbours after sorting.** The smallest element is a minimum anyway, so pair it with the next smallest to waste as little as possible;
repeat. The answer is the sum of elements at even indices of the sorted array.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's stack.
""",
            code=r"""
class ArrayPartition {
public:
    int arrayPairSum(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int sum = 0;
        for (int i = 0; i < std::ssize(a); i += 2) sum += a[i];
        return sum;
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice().sort((x, y) => x - y); let sum = 0;
  A.step('Sort, then pair neighbours. The smaller of each pair is at an even index.', A.arr('sorted', a));
  for (let i = 0; i < a.length; i += 2) { sum += a[i]; A.step(`Pair (${a[i]}, ${a[i + 1]}): add the minimum ${a[i]}. Sum ${sum}.`, A.arr('sorted', a, { hl: { [i]: 'ok', [i + 1]: 'dim' } }), A.vars({ sum })); }
  A.step(`Maximum sum of minimums: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Six numbers', 'nums = [6,2,6,5,1,2]', () => run([6, 2, 6, 5, 1, 2]));
""",
        ),
        dict(
            name='Count the values',
            idea='Counters for all possible values replace the sort.',
            approach=r"""
**Counting sort.** The numbers lie between -10,000 and 10,000. Go through the counters in order: every second number is the smaller one of its pair. `first` tells whether the next number begins a pair.

* Time: **O(n + R)** — `R` is the number of possible values, 20,001.
* Space: **O(R)** — the counters.
""",
            code=r"""
class ArrayPartition {
public:
    int arrayPairSum(const std::vector<int>& nums) {
        std::vector<int> count(20'001);
        for (int x : nums) ++count[x + 10'000];
        int sum = 0;
        bool first = true;
        for (int i = 0; i < std::ssize(count); ++i) {
            for (int k = count[i]; k > 0; --k) {
                if (first) sum += i - 10'000;
                first = !first;
            }
        }
        return sum;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const l = Math.min(...a), h = Math.max(...a), V = [...Array(h - l + 1).keys()].map(i => i + l), C = V.map(() => 0); A.step(`The values lie between ${l} and ${h}.`, A.arr('nums', a), A.arr('value', V, { noIdx: true }), A.arr('count', C, { noIdx: true })); a.forEach(x => C[x - l]++); A.step('Count every value.', A.arr('nums', a), A.arr('value', V, { noIdx: true }), A.arr('count', C, { noIdx: true })); let s = 0, f = true; V.forEach((v, i) => { for (let k = C[i]; k > 0; k--) { if (f) s += v; A.step(f ? `${v} begins a pair: add it.` : `${v} completes the pair.`, A.arr('value', V, { noIdx: true, hl: { [i]: f ? 'ok' : 'sel' } }), A.arr('count', C, { noIdx: true, hl: { [i]: f ? 'ok' : 'sel' } }), A.vars({ sum: s })); f = !f; } }); A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Six numbers', '[6,2,6,5,1,2]', () => run([6, 2, 6, 5, 1, 2]));
A.scenario('Negative numbers', '[-3,1,0,-3]', () => run([-3, 1, 0, -3]));
""",
        ),
    ],
)
