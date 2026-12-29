"""3186. Maximum Total Damage With Spell Casting"""

PROBLEM = dict(
    num=3186,
    slug='maximum-total-damage-with-spell-casting',
    title='Maximum Total Damage With Spell Casting',
    diff='Medium',
    topic='1D DP',
    spec=r"""
If a spell with damage `d` is cast, no spell with damage `d - 2`, `d - 1`, `d + 1` or `d + 2` may be cast; equal ones are allowed. Return the largest total damage.

**Example**
```
[1,1,3,4] → 6   (1 + 1 + 4)
[7,1,6,6] → 13  (1 + 6 + 6)
```

**Constraints**
* `1 <= power.length <= 10^5`, `1 <= power[i] <= 10^9`
""",
    test=r"""
static MaximumSpellDamage solution;

TEST(examples) {
    expectEqual(6LL, solution.maximumTotalDamage({1, 1, 3, 4}));
    expectEqual(13LL, solution.maximumTotalDamage({7, 1, 6, 6}));
    expectEqual(3000000000LL, solution.maximumTotalDamage({1000000000, 1000000000, 1000000000}));
    expectEqual(26LL, solution.maximumTotalDamage({5, 9, 2, 10, 2, 1, 6, 6, 3}));
}
""",
    versions=[
        dict(
            name='Sorted map with a search',
            idea='Keep the best result for each value in a sorted map and search the last allowed one.',
            approach=r"""
**Sorted map.** A `std::map` counts the copies. A second one stores the best total up to each value; the entry in front of `upper_bound(d - 3)` is the last value that does not conflict.

* Time: **O(n log n)** — tree operations.
* Space: **O(n)** — two maps.
""",
            code=r"""
class MaximumSpellDamage {
public:
    long long maximumTotalDamage(const std::vector<int>& power) {
        std::map<int, long long> sum, best;
        for (int p : power) sum[p] += p;
        long long result = 0;
        for (const auto& [damage, total] : sum) {
            auto next = best.upper_bound(damage - 3);  // the entry in front of it is the last compatible one
            result = std::max(result, total + (next == best.begin() ? 0 : std::prev(next)->second));
            best[damage] = result;
        }
        return result;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(p) {
  const S = {}; p.slice().sort((x, y) => x - y).forEach(x => (S[x] = (S[x] || 0) + x)); const B = {}; let r = 0; A.step('Sum of all copies by damage, sorted.', A.arr('power', p), A.map('sum', S)); for (const d of Object.keys(S).map(Number)) { const f = Object.keys(B).map(Number).filter(x => x <= d - 3).at(-1), t = S[d] + (f === undefined ? 0 : B[f]); r = Math.max(r, t); B[d] = r; A.step(`Damage ${d}: ${f === undefined ? `nothing up to ${d - 3}` : `the last entry up to ${d - 3} is ${f} with ${B[f]}`}; total ${t}, best ${r}.`, A.map('sum', S, { hl: d }), A.map('best up to here', B, { hl: d })); } A.step(`Largest total damage: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two groups of copies', '[7,1,6,6]', () => run([7, 1, 6, 6]));
""",
        ),
        dict(
            name='Sorted values with a second pointer',
            idea='Like House Robber over the different damage values, with a gap of more than 2.',
            approach=r"""
**Take or skip a value.** Sort and group equal values. `best[i]` uses the first `i` spells. For a group that ends at `i`, either skip it or take all its copies and add the best result from values smaller than `d - 2`. The pointer to these values only moves forward.

* Time: **O(n log n)** — sorting; the DP is linear.
* Space: **O(n)** — sorted copy and table.
""",
            code=r"""
class MaximumSpellDamage {
public:
    long long maximumTotalDamage(const std::vector<int>& power) {
        std::vector<int> a = power;
        std::sort(a.begin(), a.end());
        int n = std::ssize(a);
        std::vector<long long> best(n + 1);
        for (int i = 0, allowed = 0; i < n;) {
            int j = i;
            while (j < n && a[j] == a[i]) ++j;
            while (a[allowed] < a[i] - 2) ++allowed;
            long long before = best[i];
            long long total = std::max(before, best[allowed] + static_cast<long long>(j - i) * a[i]);
            // inside the group nothing is gained yet; the whole group counts at its end
            for (++i; i < j; ++i) best[i] = before;
            best[j] = total;
        }
        return best[n];
    }
};
""",
            trace=r"""
function run(p) {
  const a = p.slice().sort((x, y) => x - y), K = [...new Set(a)], S = K.map(k => k * a.filter(x => x === k).length), B = []; A.step('Sort and group equal damages.', A.arr('power', a), A.arr('damage', K, { noIdx: true }), A.arr('group sum', S, { noIdx: true })); let q = 0; K.forEach((k, i) => { while (K[q] < k - 2) q++; const t = (q ? B[q - 1] : 0) + S[i], s = i ? B[i - 1] : 0; B[i] = Math.max(t, s); A.step(`Damage ${k}: take ${S[i]} + ${q ? B[q - 1] : 0} = ${t}, or skip with ${s}.`, A.arr('damage', K, { noIdx: true, hl: { ...(q ? { [q - 1]: 'alt' } : {}), [i]: t > s ? 'ok' : 'bad' } }), A.arr('group sum', S, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('best so far', B, { noIdx: true, hl: { [i]: 'ok' } })); }); A.step(`Largest total damage: ${B.at(-1)}.`, A.text('Result', B.at(-1), 'ok'));
}
A.scenario('Two groups of copies', '[7,1,6,6]', () => run([7, 1, 6, 6]));
A.scenario('Many values', '9 spells', () => run([5, 9, 2, 10, 2, 1, 6, 6, 3]));
""",
        ),
    ],
)
