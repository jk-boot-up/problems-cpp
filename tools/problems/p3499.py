"""3499. Maximize Active Section with Trade I"""

PROBLEM = dict(
    num=3499,
    slug='maximize-active-section-with-trade-i',
    title='Maximize Active Section with Trade I',
    diff='Medium',
    topic='Enumeration',
    spec=r"""
`1` is an active section. One trade first turns a block of ones that is surrounded by zeros into zeros, then a block of zeros that is surrounded by ones into ones. For the borders, imagine an additional `1` at both ends. Return the largest number of active sections after at most one trade.

**Example**
```
"01"      → 1
"0100"    → 4
"1000100" → 7
"01010"   → 4
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static ActiveSectionTrade solution;

TEST(examples) {
    expectEqual(1, solution.maxActiveSectionsAfterTrade("01"));
    expectEqual(4, solution.maxActiveSectionsAfterTrade("0100"));
    expectEqual(7, solution.maxActiveSectionsAfterTrade("1000100"));
    expectEqual(4, solution.maxActiveSectionsAfterTrade("01010"));
    expectEqual(0, solution.maxActiveSectionsAfterTrade("000"));
}
""",
    versions=[
        dict(
            name='List of all blocks',
            idea='Store the lengths of the zero blocks, then test each neighbouring pair.',
            approach=r"""
**Two steps.** Splitting at the ones gives the zero blocks; empty parts between neighbouring ones are ignored.

* Time: **O(n)** — splitting and one pass.
* Space: **O(n)** — the blocks.
""",
            code=r"""
class ActiveSectionTrade {
public:
    int maxActiveSectionsAfterTrade(const std::string& s) {
        std::vector<int> gaps;
        int zeros = 0, gain = 0;
        for (const std::string& part : split(s, '1')) {
            if (part.empty()) continue;
            gaps.push_back(static_cast<int>(part.size()));
            zeros += std::ssize(part);
        }
        for (int i = 1; i < std::ssize(gaps); ++i) gain = std::max(gain, gaps[i - 1] + gaps[i]);
        return std::ssize(s) - zeros + gain;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const G = [...s.matchAll(/0+/g)].map(m => [m.index, m[0].length]), L = G.map(x => x[1]), o = [...s].filter(c => c === '1').length; let g = 0; A.step('The string.', A.chars('s', s)); A.step('Collect the lengths of all zero blocks.', A.chars('s', s, { hl: Object.fromEntries([...s].map((c, i) => [i, c === '0' ? 'alt' : ''])) }), A.arr('gaps', L), A.vars({ ones: o })); for (let i = 1; i < L.length; i++) { const x = L[i - 1] + L[i]; g = Math.max(g, x); A.step(`${L[i - 1]} + ${L[i]} = ${x}.`, A.chars('s', s, { range: [G[i - 1][0], G[i][0] + L[i] - 1] }), A.arr('gaps', L, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ gain: g })); } if (L.length < 2) A.step('There is no neighbouring pair.', A.arr('gaps', L)); A.step(`Largest gain ${g}.`, A.vars({ ones: o, gain: g })); A.step(`${o} + ${g} = ${o + g}.`, A.text('Result', o + g, 'ok'));
}
A.scenario('Three gaps', '"0100110001"', () => run('0100110001'));
A.scenario('Only one gap', '"1001"', () => run('1001'));
""",
        ),
        dict(
            name='Two neighbouring gaps',
            idea='A trade fills two neighbouring blocks of zeros, and the ones between them come back.',
            approach=r"""
**Effect of a trade.** Removing a block of ones joins the zero blocks on both sides. Filling this joined block gives back the ones and adds both zero blocks. So the gain is the sum of two neighbouring zero blocks; without two of them, no trade is possible.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ActiveSectionTrade {
public:
    int maxActiveSectionsAfterTrade(const std::string& s) {
        int ones = 0, before = 0, gain = 0;
        for (int i = 0, j = 0; i < std::ssize(s); i = j) {
            while (j < std::ssize(s) && s[j] == s[i]) ++j;
            if (s[i] == '1') {
                ones += j - i;
                continue;
            }
            if (before > 0) gain = std::max(gain, before + j - i);
            before = j - i;
        }
        return ones + gain;
    }
};
""",
            trace=r"""
function run(s) {
  let o = 0, b = 0, g = 0, B = -1, y = null; A.step('Go through the blocks of equal characters.', A.chars('s', s)); for (let i = 0, j = 0; i < s.length; i = j) { while (j < s.length && s[j] === s[i]) j++; const l = j - i; let t; if (s[i] === '1') { o += l; t = `${l} one${l > 1 ? 's' : ''}`; } else { t = `${l} zero${l > 1 ? 's' : ''}${b ? `; with the ${b} before: gain ${b + l}` : ', no block before'}`; if (b && b + l > g) { g = b + l; y = [B, j - 1]; } b = l; B = i; } A.step(`Block ${i} to ${j - 1}: ${t}.`, A.chars('s', s, { range: [i, j - 1], hl: Object.fromEntries([...Array(l).keys()].map(k => [i + k, s[i] === '1' ? 'ok' : 'alt'])) }), A.vars({ ones: o, gain: g })); } if (y) A.step('The best trade makes this part completely active.', A.chars('after the trade', [...s].map((c, i) => (i >= y[0] && i <= y[1] ? '1' : c)), { range: y, hl: Object.fromEntries([...Array(y[1] - y[0] + 1).keys()].map(i => [y[0] + i, 'ok'])) })); else A.step('There are no two blocks of zeros: no trade is possible.', A.chars('s', s)); A.step(`${o} + ${g} = ${o + g}.`, A.text('Result', o + g, 'ok'));
}
A.scenario('Three gaps', '"0100110001"', () => run('0100110001'));
A.scenario('Only one gap', '"1001"', () => run('1001'));
""",
        ),
    ],
)
