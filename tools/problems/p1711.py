"""1711. Count Good Meals"""

PROBLEM = dict(
    num=1711,
    slug='count-good-meals',
    title='Count Good Meals',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Two different items form a good meal if the sum of their values is a power of two. Return the number of good meals modulo `10^9 + 7`; items with equal values count separately.

**Example**
```
[1,3,5,7,9]     → 4
[1,1,1,3,3,3,7] → 15
```

**Constraints**
* `1 <= n <= 10^5`, values from `0` to `2^20`
""",
    test=r"""
static GoodMeals solution;

TEST(examples) {
    expectEqual(4, solution.countPairs({1, 3, 5, 7, 9}));
    expectEqual(15, solution.countPairs({1, 1, 1, 3, 3, 3, 7}));
    expectEqual(1, solution.countPairs({0, 1}));
    expectEqual(1, solution.countPairs({1048576, 1048576}));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Add up each pair and test for a power of two.',
            approach=r"""
**Brute force.** A positive number is a power of two if `sum & (sum - 1)` is 0, because then only one bit is set.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class GoodMeals {
public:
    int countPairs(const std::vector<int>& deliciousness) {
        long long meals = 0;
        for (int i = 0; i < std::ssize(deliciousness); ++i) {
            for (int j = 0; j < i; ++j) {
                int sum = deliciousness[i] + deliciousness[j];
                if (sum > 0 && (sum & (sum - 1)) == 0) ++meals;
            }
        }
        return static_cast<int>(meals % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let t = 0; A.step('Add up each pair.', A.arr('values', a)); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) { const s = a[i] + a[j], o = s > 0 && !(s & (s - 1)); if (o) t++; A.step(`${a[j]} + ${a[i]} = ${s}, in binary ${s.toString(2)}: ${o ? 'a power of two' : 'no power of two'}.`, A.arr('values', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.vars({ meals: t })); } A.step(`${t} good meals.`, A.text('Result', t, 'ok'));
}
A.scenario('Different values', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
""",
        ),
        dict(
            name='Look up every power of two',
            idea='Only 22 sums are possible, so ask the map for each missing partner.',
            approach=r"""
**Like Two Sum, 22 times.** The largest sum is `2^21`, so the powers `2^0 … 2^21` are candidates. For each value, look up how many earlier items have the value `power - x`, then add the value to the map.

* Time: **O(22 · n)** — 22 lookups per item.
* Space: **O(n)** — the map.
""",
            code=r"""
class GoodMeals {
public:
    int countPairs(const std::vector<int>& deliciousness) {
        MyHashMap<int, int> seen;
        long long meals = 0;
        for (int x : deliciousness) {
            for (int power = 1; power <= 1 << 21; power *= 2) meals += seen.getOrDefault(power - x, 0);
            ++seen[x];
        }
        return static_cast<int>(meals % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(a) {
  const M = {}; let t = 0; A.step('For each item, look for a partner with a sum of 1, 2, 4, 8, 16, …', A.arr('values', a)); a.forEach((x, i) => { const F = []; let n = 0; for (let p = 1; p <= 2 * Math.max(...a) * 2; p *= 2) { const c = M[p - x] || 0; if (c) { F.push(`${c} · ${p - x} for ${p}`); n += c; } } t += n; M[x] = (M[x] || 0) + 1; A.step(`${x}: ${F.length ? F.join(', ') : 'no partner yet'}.`, A.arr('values', a, { hl: { [i]: 'cur' } }), A.map('count', M, { hl: x }), A.vars({ meals: t })); }); A.step(`${t} good meals.`, A.text('Result', t, 'ok'));
}
A.scenario('Different values', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
A.scenario('Equal values', '[1,1,1,3,3,3,7]', () => run([1, 1, 1, 3, 3, 3, 7]));
""",
        ),
    ],
)
