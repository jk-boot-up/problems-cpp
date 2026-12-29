"""771. Jewels and Stones"""

PROBLEM = dict(
    num=771,
    slug='jewels-and-stones',
    title='Jewels and Stones',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
`jewels` lists the letter types that are jewels; `stones` lists your stones. Return how many of your stones are jewels (case-sensitive).

**Example**
```
jewels = "aA", stones = "aAAbbbb" → 3,   jewels = "z", stones = "ZZ" → 0
```

**Constraints**
* `1 <= jewels.length, stones.length <= 50`; letters only.
""",
    test=r"""
static JewelsAndStones solution;

static void counts(const std::string& j, const std::string& s, int expected) {
    expectEqual(expected, solution.numJewelsInStones(j, s));
}

TEST(countsTable) {
    counts("aA", "aAAbbbb", 3);
    counts("z", "ZZ", 0);
}
""",
    versions=[
        dict(
            name='Search each stone among the jewels',
            idea='Go through the jewels for every stone.',
            approach=r"""
**Brute force.** This is fast enough, because there are at most 52 different jewels.

* Time: **O(j · s)** — up to `j` comparisons for each of the `s` stones.
* Space: **O(1)**
""",
            code=r"""
class JewelsAndStones {
public:
    int numJewelsInStones(const std::string& jewels, const std::string& stones) {
        int count = 0;
        for (char stone : stones)
            if (static_cast<int>(jewels.find(stone)) >= 0) ++count;
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(j, s) {
  let c = 0; A.step('Test each stone.', A.chars('jewels', j), A.chars('stones', s)); [...s].forEach((x, i) => { const k = j.indexOf(x); if (k >= 0) c++; A.step(k >= 0 ? `${x} is a jewel.` : `${x} is no jewel.`, A.chars('jewels', j, { hl: k >= 0 ? { [k]: 'ok' } : {} }), A.chars('stones', s, { hl: { [i]: k >= 0 ? 'ok' : 'bad' } }), A.vars({ count: c })); }); A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Three jewels', '"aA" and "aAAbbbb"', () => run('aA', 'aAAbbbb'));
A.scenario('Small and capital letter', '"z" and "ZZ"', () => run('z', 'ZZ'));
""",
        ),
        dict(
            name='Lookup table',
            idea='Mark the jewel letters in a lookup table, then count stones that are marked.',
            approach=r"""
**Boolean table.** `isJewel[128]` marks each jewel letter; count stones with a mark.

* Time: **O(j + s)** — two passes.
* Space: **O(1)** — 128 flags.
""",
            code=r"""
class JewelsAndStones {
public:
    int numJewelsInStones(const std::string& jewels, const std::string& stones) {
        std::vector<bool> isJewel(128);
        for (char c : jewels) isJewel[c] = true;
        int count = 0;
        for (char c : stones)
            if (isJewel[c]) ++count;
        return count;
    }
};
""",
            trace=r"""
function run(j, s) {
  let count = 0;
  A.step(`Jewel types: ${[...j].join(', ')}.`, A.chars('jewels', j));
  [...s].forEach((c, i) => { const hit = j.includes(c); if (hit) count++; A.step(`'${c}' ${hit ? 'is a jewel' : 'is not a jewel'}. Count ${count}.`, A.chars('stones', s, { hl: { [i]: hit ? 'ok' : 'dim' } })); });
  A.step(`${count} jewels.`, A.text('Result', count, 'ok'));
}
A.scenario('Classic', 'jewels = "aA", stones = "aAAbbbb"', () => run('aA', 'aAAbbbb'));
""",
        ),
    ],
)
