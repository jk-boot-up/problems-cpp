"""2176. Count Equal and Divisible Pairs in an Array"""

PROBLEM = dict(
    num=2176,
    slug='count-equal-and-divisible-pairs-in-an-array',
    title='Count Equal and Divisible Pairs in an Array',
    diff='Easy',
    topic='Number Theory',
    spec=r"""
Count the pairs `i < j` with `nums[i] == nums[j]` for which `i · j` is divisible by `k`.

**Example**
```
[3,1,2,2,2,1,3], k = 2 → 4
[1,2,3,4], k = 1       → 0
```

**Constraints**
* `1 <= nums.length <= 100`, values and `k` up to `100`
""",
    test=r"""
static EqualDivisiblePairs solution;

TEST(examples) {
    expectEqual(4, solution.countPairs({3, 1, 2, 2, 2, 1, 3}, 2));
    expectEqual(0, solution.countPairs({1, 2, 3, 4}, 1));
    expectEqual(6, solution.countPairs({5, 5, 5, 5}, 1));
    expectEqual(15, solution.countPairs({7, 7, 7, 7, 7, 7, 7, 7}, 6));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Check both conditions for each pair.',
            approach=r"""
**Brute force.** For 100 elements, fewer than 5000 pairs.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class EqualDivisiblePairs {
public:
    int countPairs(const std::vector<int>& nums, int k) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[i] == nums[j] && i * j % k == 0) ++pairs;
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let p = 0; A.step('Look at pairs of equal values.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { if (a[i] !== a[j]) continue; const o = i * j % k === 0; if (o) p++; A.step(`Indices ${i} and ${j}: ${i} · ${j} = ${i * j} is ${o ? '' : 'not '}divisible by ${k}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad' } }), A.vars({ pairs: p })); } A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Three values', 'k = 2', () => run([3, 1, 2, 2, 2, 1, 3], 2));
""",
        ),
        dict(
            name='Group by common divisor with k',
            idea='Whether i · j is divisible by k depends only on gcd(i, k) and gcd(j, k).',
            approach=r"""
**Few classes.** For each value, count the earlier indices by `gcd(i, k)`. The index `j` fits every class `d` with `d · gcd(j, k)` divisible by `k`. The index 0 belongs to the class `k`, since `gcd(0, k) = k`.

* Time: **O(n · k)** — up to `k` classes per index; only divisors of `k` are non-empty.
* Space: **O(v · k)** — the counters for `v` different values.
""",
            code=r"""
class EqualDivisiblePairs {
public:
    int countPairs(const std::vector<int>& nums, int k) {
        MyHashMap<int, std::vector<int>> byValue;  // value -> count by gcd(i, k)
        int pairs = 0;
        for (int j = 0; j < std::ssize(nums); ++j) {
            std::vector<int>& count = byValue[nums[j]];
            if (count.empty()) count.resize(k + 1);
            int g = std::gcd(j, k);
            for (int d = 1; d <= k; ++d) {
                if (d * g % k == 0) pairs += count[d];
            }
            ++count[g];
        }
        return pairs;
    }
};
""",
            trace=r"""
function run(a, k) {
  const G = (x, y) => (y ? G(y, x % y) : x), C = {}; let p = 0; A.step(`Greatest common divisor of each index with ${k}.`, A.arr('nums', a), A.arr(`gcd(index, ${k})`, a.map((_, i) => G(i, k)))); a.forEach((x, j) => { const g = G(j, k), m = (C[x] ??= {}); let n = 0; for (const d in m) if (d * g % k === 0) n += m[d]; p += n; m[g] = (m[g] || 0) + 1; A.step(`Index ${j}, value ${x}, class ${g}: ${n} earlier partner${n === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [j]: 'cur', ...Object.fromEntries(a.flatMap((y, i) => (i < j && y === x && i * j % k === 0 ? [[i, 'ok']] : []))) } }), A.map('classes by value', Object.fromEntries(Object.entries(C).map(([v, q]) => [v, Object.entries(q).map(([d, c]) => `${d}: ${c}`).join(', ')])), { hl: x }), A.vars({ pairs: p })); }); A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Three values', 'k = 2', () => run([3, 1, 2, 2, 2, 1, 3], 2));
A.scenario('Equal values only', 'k = 6', () => run([7, 7, 7, 7, 7, 7, 7], 6));
""",
        ),
    ],
)
