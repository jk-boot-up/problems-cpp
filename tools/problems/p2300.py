"""2300. Successful Pairs of Spells and Potions"""

PROBLEM = dict(
    num=2300,
    slug='successful-pairs-of-spells-and-potions',
    title='Successful Pairs of Spells and Potions',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A spell and potion pair succeeds if `spell × potion >= success`. For each spell, return how many potions form a successful pair with it.

**Example**
```
spells = [5,1,3], potions = [1,2,3,4,5], success = 7 → [4,0,3]
```

**Constraints**
* `1 <= n, m <= 10^5`; `1 <= success <= 10^10`
""",
    test=r"""
static SuccessfulPairs solution;

TEST(examples) {
    expectEqual({4, 0, 3}, solution.successfulPairs({5, 1, 3}, {1, 2, 3, 4, 5}, 7));
    expectEqual({2, 0, 2}, solution.successfulPairs({3, 1, 2}, {8, 5, 8}, 16));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Multiply each spell with each potion.',
            approach=r"""
**Brute force.** The product can exceed 32 bits, so calculate with `long long`.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SuccessfulPairs {
public:
    std::vector<int> successfulPairs(const std::vector<int>& spells, const std::vector<int>& potions,
                                     long long success) {
        std::vector<int> pairs(spells.size());
        for (int i = 0; i < std::ssize(spells); ++i)
            for (int potion : potions)
                if (static_cast<long long>(spells[i]) * potion >= success) ++pairs[i];
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(S, P, k) {
  const R = S.map(() => ''); A.step(`A pair is successful from ${k} on.`, A.arr('spells', S), A.arr('potions', P)); S.forEach((s, i) => { const O = P.map(p => s * p), n = O.filter(x => x >= k).length; R[i] = n; A.step(`Spell ${s}: ${n} successful product${n === 1 ? '' : 's'}.`, A.arr('spells', S, { hl: { [i]: 'cur' } }), A.arr('potions', P), A.arr('products', O, { hl: Object.fromEntries(O.map((x, j) => [j, x >= k ? 'ok' : 'bad'])) }), A.arr('pairs', R)); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Success from 7 on', '[5,1,3] and [1,2,3,4,5]', () => run([5, 1, 3], [1, 2, 3, 4, 5], 7));
A.scenario('Success from 16 on', '[3,1,2] and [8,5,8]', () => run([3, 1, 2], [8, 5, 8], 16));
""",
        ),
        dict(
            name='Sort + binary search',
            idea='Sort potions; for each spell, binary-search the weakest potion that still succeeds.',
            approach=r"""
**Lower bound.** Sort potions. For a spell `s`, the smallest potion needed is `ceil(success / s)`; binary-search its position; every potion
from there on works. Use `long long` arithmetic.

* Time: **O((n + m) log m)** — sort plus one search per spell.
* Space: **O(m)** — the sorted copy.
""",
            code=r"""
class SuccessfulPairs {
public:
    std::vector<int> successfulPairs(const std::vector<int>& spells, const std::vector<int>& potions,
                                     long long success) {
        std::vector<int> p = potions;
        std::sort(p.begin(), p.end());
        std::vector<int> out(spells.size());
        for (int i = 0; i < std::ssize(spells); ++i) {
            long long need = (success + spells[i] - 1) / spells[i];
            int lo = 0, hi = std::ssize(p);
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (p[mid] < need) lo = mid + 1;
                else hi = mid;
            }
            out[i] = std::ssize(p) - lo;
        }
        return out;
    }
};
""",
            trace=r"""
function run(spells, potions, success) {
  const p = potions.slice().sort((a, b) => a - b), out = [];
  A.step('Sort the potions so the strong ones are at the end.', A.arr('potions (sorted)', p), A.vars({ success }));
  spells.forEach(s => {
    const need = Math.ceil(success / s); let lo = 0; while (lo < p.length && p[lo] < need) lo++;
    out.push(p.length - lo);
    A.step(`Spell ${s} needs a potion of at least ${need}. Binary search finds index ${lo}: ${p.length - lo} potion${p.length - lo === 1 ? '' : 's'} work.`, A.arr('potions (sorted)', p, { hl: Object.fromEntries(p.map((_, i) => [i, i >= lo ? 'ok' : 'dim'])) }), A.arr('answer', out));
  });
}
A.scenario('Classic', 'spells = [5,1,3], potions = [1,2,3,4,5], success = 7', () => run([5, 1, 3], [1, 2, 3, 4, 5], 7));
""",
        ),
    ],
)
