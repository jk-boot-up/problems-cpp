"""1588. Sum of All Odd Length Subarrays"""

PROBLEM = dict(
    num=1588,
    slug='sum-of-all-odd-length-subarrays',
    title='Sum of All Odd Length Subarrays',
    diff='Easy',
    topic='Math',
    spec=r"""
Return the sum of all elements of all **odd-length** subarrays of `arr`.

**Example**
```
[1,4,2,5,3] → 58
[1,2]       → 3
[10,11,12]  → 66
```

**Constraints**
* `1 <= arr.length <= 100`
""",
    test=r"""
static SumOddLengthSubarrays solution;

TEST(examples) {
    expectEqual(58, solution.sumOddLengthSubarrays({1, 4, 2, 5, 3}));
    expectEqual(3, solution.sumOddLengthSubarrays({1, 2}));
    expectEqual(66, solution.sumOddLengthSubarrays({10, 11, 12}));
    expectEqual(7, solution.sumOddLengthSubarrays({7}));
}
""",
    versions=[
        dict(
            name='Prefix sums over every odd length',
            idea='Try every start and every odd length, reading each sum from prefix sums.',
            approach=r"""
**Enumerate with prefix sums.** `prefix[j] - prefix[i]` is the sum of `arr[i..j-1]`. Loop over every start and every odd length.

* Time: **O(n²)** — one subtraction for each start and odd length.
* Space: **O(n)** — the prefix array.
""",
            code=r"""
class SumOddLengthSubarrays {
public:
    int sumOddLengthSubarrays(const std::vector<int>& arr) {
        int n = std::ssize(arr), sum = 0;
        std::vector<int> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + arr[i];
        for (int i = 0; i < n; ++i)
            for (int len = 1; i + len <= n; len += 2) sum += prefix[i + len] - prefix[i];
        return sum;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(arr) {
  const n = arr.length, p = [0]; arr.forEach(v => p.push(p[p.length - 1] + v)); let sum = 0;
  A.step('Prefix sums let each subarray sum be read in O(1).', A.arr('arr', arr), A.arr('prefix', p));
  for (let i = 0; i < n; i++) for (let len = 1; i + len <= n; len += 2) { const s = p[i + len] - p[i]; sum += s; A.step(`arr[${i}..${i + len - 1}] sums to ${s}.`, A.arr('arr', arr, { range: [i, i + len - 1] }), A.vars({ total: sum })); }
  A.step(`Total: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Small', '[10,11,12]', () => run([10, 11, 12]));
""",
        ),
        dict(
            name='Contribution counting',
            idea='Count how many odd-length subarrays contain each element and add value × count.',
            approach=r"""
**Contribution.** Element `i` is in `(i + 1) · (n - i)` subarrays (choose a start at or before it and an end at or after it). Of these,
`((i + 1) · (n - i) + 1) / 2` have odd length. Add `arr[i]` times that count.

* Time: **O(n)** — one multiplication per number.
* Space: **O(1)**.
""",
            code=r"""
class SumOddLengthSubarrays {
public:
    int sumOddLengthSubarrays(const std::vector<int>& arr) {
        int n = std::ssize(arr), sum = 0;
        for (int i = 0; i < n; ++i) sum += arr[i] * (((i + 1) * (n - i) + 1) / 2);
        return sum;
    }
};
""",
            trace=r"""
function run(arr) {
  const n = arr.length, counts = []; let sum = 0;
  A.step('Instead of listing subarrays, count how many odd-length ones contain each element.', A.arr('arr', arr));
  arr.forEach((v, i) => { const all = (i + 1) * (n - i), odd = Math.floor((all + 1) / 2); counts.push(odd); sum += v * odd; A.step(`Index ${i}: ${i + 1} starts × ${n - i} ends = ${all} subarrays, ${odd} of odd length. Adds ${v} × ${odd} = ${v * odd}.`, A.arr('arr', arr, { hl: { [i]: 'cur' } }), A.arr('odd count', counts), A.vars({ sum })); });
  A.step(`Total: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Example', '[1,4,2,5,3]', () => run([1, 4, 2, 5, 3]));
""",
        ),
    ],
)
