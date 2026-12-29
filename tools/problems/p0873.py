"""873. Length of Longest Fibonacci Subsequence"""

PROBLEM = dict(
    num=873,
    slug='length-of-longest-fibonacci-subsequence',
    title='Length of Longest Fibonacci Subsequence',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
`arr` is strictly increasing. Return the length of the longest subsequence of at least three elements in which each element from the third on is the sum of the two before it, or 0.

**Example**
```
[1,2,3,4,5,6,7,8]   → 5   (1,2,3,5,8)
[1,3,7,11,12,14,18] → 3
```

**Constraints**
* `3 <= arr.length <= 1000`
""",
    test=r"""
static LongestFibonacciSubsequence solution;

TEST(examples) {
    expectEqual(5, solution.lenLongestFibSubseq({1, 2, 3, 4, 5, 6, 7, 8}));
    expectEqual(3, solution.lenLongestFibSubseq({1, 3, 7, 11, 12, 14, 18}));
    expectEqual(0, solution.lenLongestFibSubseq({1, 2, 4}));
}
""",
    versions=[
        dict(
            name='Follow every starting pair',
            idea='The first two elements determine the whole sequence; look up the next one in a set.',
            approach=r"""
**Hash set.** The values at least double every two steps, so a sequence has at most about 43 elements up to `10^9`. Follow each pair until the next sum is missing.

* Time: **O(n² log V)** — `V` is the largest value.
* Space: **O(n)** — the set.
""",
            code=r"""
class LongestFibonacciSubsequence {
public:
    int lenLongestFibSubseq(const std::vector<int>& arr) {
        MyHashSet<int> values;
        for (int x : arr) values.insert(x);
        int best = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            for (int j = i + 1; j < std::ssize(arr); ++j) {
                int a = arr[i], b = arr[j], length = 2;
                while (values.contains(a + b)) {
                    b += a;
                    a = b - a;
                    ++length;
                }
                if (length > 2) best = std::max(best, length);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const S = new Set(a); let b = 0; A.step('Follow each pair as long as the next sum exists.', A.arr('arr', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const q = [a[i], a[j]]; while (S.has(q.at(-1) + q.at(-2))) q.push(q.at(-1) + q.at(-2)); if (q.length > 2) b = Math.max(b, q.length); if (q.length > 2 || i === 0) A.step(q.length > 2 ? `${q.join(', ')}: length ${q.length}.` : `${q.join(', ')}: ${q[0] + q[1]} is missing.`, A.arr('arr', a, { hl: Object.fromEntries(a.map((x, k) => [k, q.includes(x) ? (q.length > 2 ? 'ok' : 'bad') : ''])) }), A.vars({ best: b })); } A.step(b ? `Longest: ${b}.` : 'There is no such subsequence.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Short sequences', '7 numbers', () => run([1, 3, 7, 11, 12, 14, 18]));
""",
        ),
        dict(
            name='DP over the last two elements',
            idea='The last two elements determine the one before them, which two pointers find.',
            approach=r"""
**State = pair.** `length[j][k]` is the longest sequence ending with `arr[j], arr[k]`. For the last element `arr[k]`, look for pairs `i < j` with `arr[i] + arr[j] = arr[k]` using two pointers from both ends; then `length[j][k] = length[i][j] + 1`, starting with 2 for any pair.

* Time: **O(n²)** — a linear scan per last element.
* Space: **O(n²)** — the table.
""",
            code=r"""
class LongestFibonacciSubsequence {
public:
    int lenLongestFibSubseq(const std::vector<int>& arr) {
        int n = std::ssize(arr), best = 0;
        std::vector<std::vector<int>> length(n, std::vector<int>(n));
        for (int k = 2; k < n; ++k) {
            for (int i = 0, j = k - 1; i < j;) {
                int sum = arr[i] + arr[j];
                if (sum < arr[k]) ++i;
                else if (sum > arr[k]) --j;
                else {
                    length[j][k] = std::max(2, length[i][j]) + 1;
                    best = std::max(best, length[j][k]);
                    ++i;
                    --j;
                }
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, L = {}; let b = 0; A.step('For each last element, find two earlier ones that add up to it.', A.arr('arr', a)); for (let k = 2; k < n; k++) { let i = 0, j = k - 1; const f = [], h = { [k]: 'cur' }; while (i < j) { const s = a[i] + a[j]; if (s < a[k]) i++; else if (s > a[k]) j--; else { const v = Math.max(2, L[`${a[i]}, ${a[j]}`] || 0) + 1; L[`${a[j]}, ${a[k]}`] = v; b = Math.max(b, v); f.push(`${a[i]} + ${a[j]}, length ${v}`); h[i] = h[j] = 'ok'; i++; j--; } } A.step(`${a[k]} = ${f.join('; ') || 'no sum of two earlier elements'}.`, A.arr('arr', a, { hl: h }), A.map('length by last two elements', L), A.vars({ best: b })); } A.step(b ? `Longest: ${b}.` : 'There is no such subsequence.', A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('One to eight', '8 numbers', () => run([1, 2, 3, 4, 5, 6, 7, 8]));
A.scenario('Short sequences', '7 numbers', () => run([1, 3, 7, 11, 12, 14, 18]));
""",
        ),
    ],
)
