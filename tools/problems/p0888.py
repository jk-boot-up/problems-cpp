"""888. Fair Candy Swap"""

PROBLEM = dict(
    num=888,
    slug='fair-candy-swap',
    title='Fair Candy Swap',
    diff='Easy',
    topic='Hash Map',
    spec=r"""
Alice and Bob have boxes with candies and different totals. Each gives one box to the other so that both have the same total afterwards. Return `[Alice's box, Bob's box]`; any valid answer will do.

**Example**
```
alice = [1,1], bob = [2,2] → [1,2]
alice = [1,2], bob = [2,3] → [1,2]
alice = [2], bob = [1,3]   → [2,3]
```

**Constraints**
* up to `10^4` boxes each; an answer exists
""",
    test=r"""
static FairCandySwap solution;

TEST(examples) {
    expectEqual({1, 2}, solution.fairCandySwap({1, 1}, {2, 2}));
    expectEqual({1, 2}, solution.fairCandySwap({1, 2}, {2, 3}));
    expectEqual({2, 3}, solution.fairCandySwap({2}, {1, 3}));
    expectEqual({5, 4}, solution.fairCandySwap({1, 2, 5}, {2, 4}));
}
""",
    versions=[
        dict(
            name='Try all pairs',
            idea='Compare the difference of each pair with the needed one.',
            approach=r"""
**Brute force.** Compute both sums once; then each pair takes constant time.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class FairCandySwap {
public:
    std::vector<int> fairCandySwap(const std::vector<int>& aliceSizes, const std::vector<int>& bobSizes) {
        int difference = 0;
        for (int y : bobSizes) difference += y;
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes)
            for (int y : bobSizes)
                if (2 * (y - x) == difference) return {x, y};
        throw std::invalid_argument("no fair swap");
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b) {
  const S = v => v.reduce((x, y) => x + y), p = S(a), q = S(b); A.step(`Alice has ${p}, Bob has ${q}.`, A.arr('alice', a), A.arr('bob', b)); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) { const u = p - a[i] + b[j], v = q - b[j] + a[i], o = u === v; A.step(`Swap ${a[i]} and ${b[j]}: ${u} and ${v}.`, A.arr('alice', a, { hl: { [i]: o ? 'ok' : 'cur' } }), A.arr('bob', b, { hl: { [j]: o ? 'ok' : 'cur' } })); if (o) { A.step('Both have the same.', A.arr('Result', [a[i], b[j]])); return; } }
}
A.scenario('Bob has more', '[2,6,1] and [5,4,6]', () => run([2, 6, 1], [5, 4, 6]));
""",
        ),
        dict(
            name='Look up the needed partner',
            idea="The difference of the sums fixes which box Bob must give for each of Alice's.",
            approach=r"""
**Solve for y.** Alice gives `x` and gets `y`: `A - x + y = B - y + x`, so `y = x + (B - A) / 2`. Store Bob's sizes in a set and test each `x`.

* Time: **O(n + m)** — sums, set and one lookup per box.
* Space: **O(m)** — Bob's sizes.
""",
            code=r"""
class FairCandySwap {
public:
    std::vector<int> fairCandySwap(const std::vector<int>& aliceSizes, const std::vector<int>& bobSizes) {
        int difference = 0;
        MyHashSet<int> bob;
        for (int y : bobSizes) {
            difference += y;
            bob.insert(y);
        }
        for (int x : aliceSizes) difference -= x;
        for (int x : aliceSizes)
            if (bob.contains(x + difference / 2)) return {x, x + difference / 2};
        throw std::invalid_argument("no fair swap");
    }
};
""",
            trace=r"""
function run(a, b) {
  const S = v => v.reduce((x, y) => x + y), p = S(a), q = S(b), d = (q - p) / 2, B = new Set(b); A.step(`Alice has ${p}, Bob has ${q}.`, A.arr('alice', a), A.arr('bob', b)); A.step(`Bob's box must be ${d < 0 ? `${-d} smaller` : `${d} larger`} than Alice's.`, A.hashTable("Bob's sizes", B), A.vars({ difference: d })); for (let i = 0; i < a.length; i++) { const y = a[i] + d, o = B.has(y); A.step(`Alice gives ${a[i]}: she needs ${y}, ${o ? 'Bob has it' : 'Bob has no such box'}.`, A.arr('alice', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable("Bob's sizes", B, { hl: y })); if (o) { A.step(`Both have ${p - a[i] + y} now.`, A.arr('Result', [a[i], y])); return; } }
}
A.scenario('Alice has more', '[1,2,5] and [2,4]', () => run([1, 2, 5], [2, 4]));
A.scenario('Bob has more', '[2,6,1] and [5,4,6]', () => run([2, 6, 1], [5, 4, 6]));
""",
        ),
    ],
)
