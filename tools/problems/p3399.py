"""3399. Smallest Substring With Identical Characters II"""

PROBLEM = dict(
    num=3399,
    slug='smallest-substring-with-identical-characters-ii',
    title='Smallest Substring With Identical Characters II',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
Flip at most `numOps` characters of the binary string `s`. Return the smallest possible length of the longest group of equal characters.

**Example**
```
"000001", numOps = 1 → 2
"0000", numOps = 2   → 1
"0101", numOps = 0   → 1
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static ShortestIdenticalRun solution;

TEST(examples) {
    expectEqual(2, solution.minLength("000001", 1));
    expectEqual(1, solution.minLength("0000", 2));
    expectEqual(1, solution.minLength("0101", 0));
    expectEqual(2, solution.minLength("0011", 1));
    expectEqual(3, solution.minLength("0000000111", 1));
    expectEqual(7, solution.minLength("0000000", 0));
}
""",
    versions=[
        dict(
            name='Split the longest group',
            idea='Use each flip where the longest piece currently is.',
            approach=r"""
**Heap.** With `f` flips, a group of `g` falls into `f + 1` pieces whose longest has `g / (f + 1)` characters. Always give the next flip to the group with the longest piece. If length 1 is impossible for the whole string, the result is at least 2.

* Time: **O(n + k log n)** — one heap operation for each of the `k` flips.
* Space: **O(n)** — the groups.
""",
            code=r"""
class ShortestIdenticalRun {
public:
    int minLength(const std::string& s, int numOps) {
        int n = std::ssize(s), odd = 0;
        for (int i = 0; i < n; ++i)
            if ((s[i] - '0') != i % 2) ++odd;
        if (std::min(odd, n - odd) <= numOps) return 1;
        // longest piece, group length, pieces
        auto groupsOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(groupsOrder)> groups(groupsOrder);
        for (int i = 1, from = 0; i <= n; ++i) {
            if (i < n && s[i] == s[from]) continue;
            groups.push({i - from, i - from, 1});
            from = i;
        }
        while (numOps-- > 0) {
            std::vector<int> g = groups.top();
            groups.pop();
            ++g[2];
            g[0] = g[1] / g[2];
            groups.push(std::move(g));
        }
        return std::max(2, groups.top()[0]);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s, k) {
  const n = s.length, G = [...s.matchAll(/(.)\1*/g)].map(m => m[0].length), P = G.map(() => 1), d = [...s].filter((c, i) => +c !== i % 2).length, m = Math.min(d, n - d), L = () => G.map((g, i) => Math.floor(g / P[i])); A.step('Groups of equal characters.', A.chars('s', s), A.arr('group lengths', G)); A.step(`An alternating string would need ${m} flips, more than ${k}.`, A.chars('s', s)); for (let q = 1; q <= k; q++) { const l = L(), i = l.indexOf(Math.max(...l)); P[i]++; A.step(`Flip ${q}: split group ${i} into ${P[i]} pieces of at most ${L()[i]}.`, A.arr('group lengths', G, { hl: { [i]: 'cur' } }), A.arr('pieces', P, { hl: { [i]: 'cur' } }), A.arr('longest piece', L(), { hl: { [i]: 'ok' } })); } const r = Math.max(2, ...L()); A.step(`Smallest length: ${r}.`, A.arr('longest piece', L()), A.text('Result', r, 'ok'));
}
A.scenario('Two long groups', 'numOps = 2', () => run('00000000011111', 2));
""",
        ),
        dict(
            name='Search the allowed length',
            idea='For an allowed length, the number of necessary changes is easy to count.',
            approach=r"""
**Two cases.** Length 1 means that the string alternates: compare it with `0101…`; the differences, or all others, must be flipped. For length `L >= 2`, a group of `g` characters needs `g / (L + 1)` flips: flip every `(L + 1)`-th one. If the group ends exactly there, flip the last but one, so that no neighbour group grows. More length never needs more flips, so search it by bisection.

* Time: **O(n log n)** — one pass per round.
* Space: **O(1)**
""",
            code=r"""
class ShortestIdenticalRun {
public:
    int minLength(const std::string& s, int numOps) {
        int n = std::ssize(s), odd = 0;
        for (int i = 0; i < n; ++i)
            if ((s[i] - '0') != i % 2) ++odd;
        if (std::min(odd, n - odd) <= numOps) return 1;
        int lo = 2, hi = n;
        while (lo < hi) {
            int length = std::midpoint(lo, hi);
            if (flips(s, length) <= numOps) hi = length;
            else lo = length + 1;
        }
        return lo;
    }

private:
    int flips(const std::string& s, int length) {
        int flips = 0;
        for (int i = 0, from = 0; i <= std::ssize(s); ++i) {
            if (i < std::ssize(s) && s[i] == s[from]) continue;
            flips += (i - from) / (length + 1);
            from = i;
        }
        return flips;
    }
};
""",
            trace=r"""
function run(s, k) {
  const n = s.length, G = [...s.matchAll(/(.)\1*/g)].map(m => m[0].length); A.step(`At most ${k} flip${k === 1 ? '' : 's'}.`, A.chars('s', s), A.arr('group lengths', G)); const d = [...s].filter((c, i) => +c !== i % 2).length, m = Math.min(d, n - d); A.step(`Length 1 needs an alternating string: ${m} flips${m <= k ? ', possible' : ', too many'}.`, A.chars('s', s), A.chars('alternating', [...s].map((_, i) => (i + (d <= n - d ? 0 : 1)) % 2))); if (m <= k) { A.step('No shorter groups are possible.', A.vars({ length: 1 })); A.step('Length 1.', A.text('Result', 1, 'ok')); return; } let l = 2, h = n; while (l < h) { const L = (l + h) >> 1, F = G.map(g => Math.floor(g / (L + 1))), t = F.reduce((a, b) => a + b); A.step(`Length ${L}: ${t} flip${t === 1 ? '' : 's'}. ${t <= k ? 'Possible, try less.' : 'Too many.'}`, A.arr('group lengths', G), A.arr('flips', F, { hl: Object.fromEntries(F.map((x, i) => [i, x ? (t <= k ? 'ok' : 'bad') : ''])) }), A.vars({ low: l, high: h })); if (t <= k) h = L; else l = L + 1; } A.step(`Smallest length: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Two long groups', 'numOps = 2', () => run('00000000011111', 2));
A.scenario('Alternating is possible', 'numOps = 2', () => run('0000', 2));
""",
        ),
    ],
)
