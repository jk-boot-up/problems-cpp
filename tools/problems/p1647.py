"""1647. Minimum Deletions to Make Character Frequencies Unique"""

PROBLEM = dict(
    num=1647,
    slug='minimum-deletions-to-make-character-frequencies-unique',
    title='Minimum Deletions to Make Character Frequencies Unique',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Delete as few characters as possible so that no two different letters have the same frequency. Return the number of deletions.

**Example**
```
"aab"      → 0
"aaabbbcc" → 2
"ceabaacb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, lowercase letters
""",
    test=r"""
static UniqueFrequencies solution;

TEST(examples) {
    expectEqual(0, solution.minDeletions("aab"));
    expectEqual(2, solution.minDeletions("aaabbbcc"));
    expectEqual(2, solution.minDeletions("ceabaacb"));
    expectEqual(3, solution.minDeletions("abcd"));
}
""",
    versions=[
        dict(
            name='Set of used frequencies',
            idea='Lower each frequency until it is unused.',
            approach=r"""
**No sorting.** Take the letters in any order. While the frequency is already taken, delete one more character. The order does not change the total number of deletions.

* Time: **O(n)** — at most `n` deletions in total.
* Space: **O(1)** — at most 26 values in the set.
""",
            code=r"""
class UniqueFrequencies {
public:
    int minDeletions(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        MyHashSet<int> used;
        int deletions = 0;
        for (int f : count) {
            for (; f > 0 && used.contains(f); --f) ++deletions;
            if (f > 0) used.insert(f);
        }
        return deletions;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const c = {}; [...s].sort().forEach(x => (c[x] = (c[x] || 0) + 1)); const U = new Set(); let d = 0; A.step('Count the letters.', A.chars('s', s), A.map('frequency', c)); for (const k of Object.keys(c)) { const o = c[k]; while (c[k] && U.has(c[k])) { c[k]--; d++; } if (c[k]) U.add(c[k]); A.step(o === c[k] ? `${k}: frequency ${o} is free.` : `${k}: ${o} is taken, delete ${o - c[k]} to get ${c[k]}.`, A.map('frequency', c, { hl: k }), A.hashTable('used', U, { hl: c[k] }), A.vars({ deletions: d })); } A.step(`${d} deletions.`, A.text('Result', d, 'ok'));
}
A.scenario('Two equal frequencies', '"aaabbbcc"', () => run('aaabbbcc'));
""",
        ),
        dict(
            name='Sorted frequencies with a limit',
            idea='In falling order, each frequency must be smaller than the one before it.',
            approach=r"""
**Falling limits.** Sort the 26 frequencies. From the largest on, a letter may keep at most one less than the previous letter kept, but never less than 0. Everything above is deleted.

* Time: **O(n)** — counting; sorting 26 numbers is constant.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class UniqueFrequencies {
public:
    int minDeletions(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        std::sort(count.begin(), count.end());
        int deletions = 0, limit = INT_MAX;
        for (int i = 25; i >= 0; --i) {
            int keep = std::min(count[i], limit);
            deletions += count[i] - keep;
            limit = std::max(0, keep - 1);
        }
        return deletions;
    }
};
""",
            trace=r"""
function run(s) {
  const c = {}; [...s].forEach(x => (c[x] = (c[x] || 0) + 1)); const E = Object.entries(c).sort((a, b) => b[1] - a[1]), F = E.map(e => e[1]); let l = Infinity, d = 0; A.step('Count the letters and sort by frequency.', A.chars('s', s), A.arr('letter', E.map(e => e[0]), { noIdx: true }), A.arr('frequency', F, { noIdx: true })); F.forEach((f, i) => { const k = Math.min(f, l); d += f - k; F[i] = k; A.step(`${E[i][0]}: ${l === Infinity ? 'no limit' : `at most ${l}`}, ${f === k ? `keep all ${f}` : `delete ${f - k}, keep ${k}`}.`, A.arr('letter', E.map(e => e[0]), { noIdx: true, hl: { [i]: 'cur' } }), A.arr('frequency', F, { noIdx: true, hl: { [i]: f === k ? 'ok' : 'bad' } }), A.vars({ deletions: d })); l = Math.max(0, k - 1); }); A.step(`${d} deletions.`, A.text('Result', d, 'ok'));
}
A.scenario('Two equal frequencies', '"aaabbbcc"', () => run('aaabbbcc'));
A.scenario('Frequencies down to zero', '"abcdd"', () => run('abcdd'));
""",
        ),
    ],
)
