"""923. 3Sum With Multiplicity"""

PROBLEM = dict(
    num=923,
    slug='3sum-with-multiplicity',
    title='3Sum With Multiplicity',
    diff='Medium',
    topic='Counting',
    spec=r"""
Return the number of index triples `i < j < k` with `arr[i] + arr[j] + arr[k] == target`, modulo `10^9 + 7`.

**Example**
```
[1,1,2,2,3,3,4,4,5,5], target = 8 → 20
[1,1,2,2,2,2], target = 5         → 12
```

**Constraints**
* `3 <= arr.length <= 3000`, `0 <= arr[i] <= 100`
""",
    test=r"""
static ThreeSumMultiplicity solution;

TEST(examples) {
    expectEqual(20, solution.threeSumMulti({1, 1, 2, 2, 3, 3, 4, 4, 5, 5}, 8));
    expectEqual(12, solution.threeSumMulti({1, 1, 2, 2, 2, 2}, 5));
    expectEqual(1, solution.threeSumMulti({2, 1, 3}, 6));
    expectEqual(4, solution.threeSumMulti({0, 0, 0, 0}, 0));
}
""",
    versions=[
        dict(
            name='Count pair sums on the way',
            idea='For each last element, look up how many earlier pairs have the missing sum.',
            approach=r"""
**Running table.** `pairs[s]` is the number of pairs among the earlier elements with sum `s`. First use the current element as the third one, then add all pairs that it forms with earlier elements.

* Time: **O(n²)** — every pair is added once.
* Space: **O(1)** — 201 sums.
""",
            code=r"""
class ThreeSumMultiplicity {
public:
    int threeSumMulti(const std::vector<int>& arr, int target) {
        std::vector<long long> pairs(201);
        long long total = 0;
        for (int k = 0; k < std::ssize(arr); ++k) {
            int missing = target - arr[k];
            if (missing >= 0 && missing <= 200) total += pairs[missing];
            for (int i = 0; i < k; ++i) ++pairs[arr[i] + arr[k]];
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, t) {
  const P = {}; let s = 0; A.step('Table of sums of earlier pairs.', A.arr('arr', a), A.map('pairs', P)); a.forEach((x, k) => { const m = t - x, n = P[m] || 0; s += n; A.step(`${x} as the last one needs the pair sum ${m}: ${n} pair${n === 1 ? '' : 's'}.`, A.arr('arr', a, { hl: { [k]: 'cur' } }), A.map('pairs', P, { hl: m }), A.vars({ total: s })); for (let i = 0; i < k; i++) P[a[i] + x] = (P[a[i] + x] || 0) + 1; }); A.step(`${s} triples.`, A.text('Result', s, 'ok'));
}
A.scenario('Many equal values', 'target = 5', () => run([1, 1, 2, 2, 2, 2], 5));
""",
        ),
        dict(
            name='Combine values, not indices',
            idea='There are only 101 different values; count each and choose triples of values.',
            approach=r"""
**Combinatorics.** For values `x <= y <= z` with the right sum: three different ones give `c(x) · c(y) · c(z)` triples; a value used twice gives `c(c - 1) / 2` choices for it, one used three times `c(c - 1)(c - 2) / 6`.

* Time: **O(n + V²)** — `V = 101` values; `z` follows from `x` and `y`.
* Space: **O(1)** — 101 counters.
""",
            code=r"""
class ThreeSumMultiplicity {
public:
    int threeSumMulti(const std::vector<int>& arr, int target) {
        std::vector<long long> count(101);
        for (int a : arr) ++count[a];
        long long total = 0;
        for (int x = 0; x <= 100; ++x) {
            for (int y = x; y <= 100; ++y) {
                int z = target - x - y;
                if (z < y || z > 100) continue;
                if (x == z) total += count[x] * (count[x] - 1) * (count[x] - 2) / 6;
                else if (x == y) total += count[x] * (count[x] - 1) / 2 * count[z];
                else if (y == z) total += count[x] * (count[y] * (count[y] - 1) / 2);
                else total += count[x] * count[y] * count[z];
            }
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(a, t) {
  const C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); const V = Object.keys(C).map(Number); let s = 0; A.step('Count the values.', A.arr('arr', a), A.map('count', C)); for (const x of V) for (const y of V) { const z = t - x - y; if (y < x || z < y) continue; if (!C[z]) { A.step(`${x} + ${y} needs ${z}, which does not occur.`, A.map('count', C, { hl: x }), A.vars({ total: s })); continue; } let n, m; if (x === z) { n = C[x] * (C[x] - 1) * (C[x] - 2) / 6; m = `three of ${C[x]}`; } else if (x === y) { n = C[x] * (C[x] - 1) / 2 * C[z]; m = `two of ${C[x]}, times ${C[z]}`; } else if (y === z) { n = C[x] * C[y] * (C[y] - 1) / 2; m = `${C[x]} times two of ${C[y]}`; } else { n = C[x] * C[y] * C[z]; m = `${C[x]} · ${C[y]} · ${C[z]}`; } s += n; A.step(`${x} + ${y} + ${z}: ${m} = ${n}.`, A.map('count', C, { hl: z }), A.vars({ total: s })); } A.step(`${s} triples.`, A.text('Result', s, 'ok'));
}
A.scenario('Pairs of values', 'target = 8', () => run([1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 8));
A.scenario('Equal values', 'target = 6', () => run([2, 2, 2, 2, 1, 3, 0], 6));
""",
        ),
    ],
)
