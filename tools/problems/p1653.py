"""1653. Minimum Deletions to Make String Balanced"""

PROBLEM = dict(
    num=1653,
    slug='minimum-deletions-to-make-string-balanced',
    title='Minimum Deletions to Make String Balanced',
    diff='Medium',
    topic='String',
    spec=r"""
A string of `a` and `b` is balanced if no `b` stands before an `a`. Return the fewest deletions that make `s` balanced.

**Example**
```
"aababbab" → 2
"bbaaaaabb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static MinDeletionsBalanced solution;

TEST(examples) {
    expectEqual(2, solution.minimumDeletions("aababbab"));
    expectEqual(2, solution.minimumDeletions("bbaaaaabb"));
    expectEqual(0, solution.minimumDeletions("aabb"));
    expectEqual(1, solution.minimumDeletions("ba"));
}
""",
    versions=[
        dict(
            name='Try every border',
            idea='Choose where the a part ends and count the wrong letters on both sides.',
            approach=r"""
**Brute force.** For a border `k`, delete each `b` before it and each `a` after it.

* Time: **O(n²)** — `n + 1` borders, one scan each.
* Space: **O(1)**
""",
            code=r"""
class MinDeletionsBalanced {
public:
    int minimumDeletions(const std::string& s) {
        int best = std::ssize(s);
        for (int k = 0; k <= std::ssize(s); ++k) {
            int wrong = 0;
            for (int i = 0; i < std::ssize(s); ++i)
                if (s[i] == (i < k ? 'b' : 'a')) ++wrong;
            best = std::min(best, wrong);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let b = s.length; A.step('Try each border between the a part and the b part.', A.chars('s', s)); for (let k = 0; k <= s.length; k++) { const w = [...s].map((c, i) => c === (i < k ? 'b' : 'a')), n = w.filter(Boolean).length; b = Math.min(b, n); A.step(`Border at ${k}: ${n} wrong letter${n === 1 ? '' : 's'}.`, A.chars('s', s, { hl: Object.fromEntries(w.map((x, i) => [i, x ? 'bad' : i < k ? 'ok' : 'sel'])) }), A.vars({ best: b })); } A.step(`${b} deletions.`, A.text('Result', b, 'ok'));
}
A.scenario('Mixed letters', '"aababbab"', () => run('aababbab'));
""",
        ),
        dict(
            name='Prefix and suffix counts',
            idea='Precompute the number of a after each border; count the b before it on the way.',
            approach=r"""
**Remember the counts.** The array `after` holds how many `a` stand at or after each index. Walking the border to the right, the cost is `b` before plus `after[k]`.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the suffix counts.
""",
            code=r"""
class MinDeletionsBalanced {
public:
    int minimumDeletions(const std::string& s) {
        int n = std::ssize(s), before = 0;
        std::vector<int> after(n + 1);
        for (int i = n - 1; i >= 0; --i) after[i] = after[i + 1] + (s[i] == 'a' ? 1 : 0);
        int best = after[0];
        for (int k = 1; k <= n; ++k) {
            if (s[k - 1] == 'b') ++before;
            best = std::min(best, before + after[k]);
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const n = s.length, f = new Array(n + 1).fill(0); for (let i = n - 1; i >= 0; i--) f[i] = f[i + 1] + (s[i] === 'a' ? 1 : 0); A.step('Count the a from each position to the end.', A.chars('s', s), A.arr('a after the border', f)); let b = f[0], p = 0; A.step(`Border at 0: delete all ${f[0]} a.`, A.chars('s', s), A.arr('a after the border', f, { hl: { 0: 'ok' } }), A.vars({ best: b })); for (let k = 1; k <= n; k++) { if (s[k - 1] === 'b') p++; b = Math.min(b, p + f[k]); A.step(`Border at ${k}: ${p} b before + ${f[k]} a after = ${p + f[k]}.`, A.chars('s', s, { range: [0, k - 1] }), A.arr('a after the border', f, { hl: { [k]: 'cur' } }), A.vars({ best: b })); } A.step(`${b} deletions.`, A.text('Result', b, 'ok'));
}
A.scenario('Mixed letters', '"aababbab"', () => run('aababbab'));
""",
        ),
        dict(
            name='Delete this a, or all b before it',
            idea='Each a after some b is a conflict: remove that a, or all the b seen so far.',
            approach=r"""
**Two numbers.** `deletions` is the best result for the part read so far, `b` the number of `b` in it. A `b` never causes harm at the end. For an `a`, either delete it (`deletions + 1`), or keep it and delete every `b` before it (`b`).

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinDeletionsBalanced {
public:
    int minimumDeletions(const std::string& s) {
        int deletions = 0, b = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == 'b') ++b;
            else deletions = std::min(deletions + 1, b);
        }
        return deletions;
    }
};
""",
            trace=r"""
function run(s) {
  let d = 0, b = 0; A.step('For each a, choose the cheaper way out.', A.chars('s', s)); [...s].forEach((c, i) => { if (c === 'b') { b++; A.step(`b: fine at the end. ${b} so far.`, A.chars('s', s, { hl: { [i]: 'sel' } }), A.vars({ b, deletions: d })); } else { const o = d; d = Math.min(d + 1, b); A.step(b ? `a: delete it (${o} + 1), or delete all ${b} b before it. Best: ${d}.` : 'a: no b before it, nothing to do.', A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ b, deletions: d })); } }); A.step(`${d} deletions.`, A.text('Result', d, 'ok'));
}
A.scenario('Mixed letters', '"aababbab"', () => run('aababbab'));
A.scenario('Many a after two b', '"bbaaaaabb"', () => run('bbaaaaabb'));
""",
        ),
    ],
)
