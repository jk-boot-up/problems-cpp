"""1400. Construct K Palindrome Strings"""

PROBLEM = dict(
    num=1400,
    slug='construct-k-palindrome-strings',
    title='Construct K Palindrome Strings',
    diff='Medium',
    topic='Counting',
    spec=r"""
Return whether all characters of `s` can be used to build exactly `k` non-empty palindromes.

**Example**
```
"annabelle", k = 2 → true    ("anna", "elble")
"leetcode", k = 3  → false
"true", k = 4      → true
```

**Constraints**
* `1 <= s.length, k <= 10^5`
""",
    test=r"""
static KPalindromeStrings solution;

TEST(examples) {
    expectTrue(solution.canConstruct("annabelle", 2));
    expectFalse(solution.canConstruct("leetcode", 3));
    expectTrue(solution.canConstruct("true", 4));
    expectFalse(solution.canConstruct("aa", 3));
}
""",
    versions=[
        dict(
            name='Sort the letters',
            idea='After sorting, equal letters stand together and their counts can be read off.',
            approach=r"""
**Runs.** Every run of odd length needs its own palindrome.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted letters.
""",
            code=r"""
class KPalindromeStrings {
public:
    bool canConstruct(const std::string& s, int k) {
        std::string letters = s;
        std::sort(letters.begin(), letters.end());
        int odd = 0;
        for (int i = 0, j = 0; i < std::ssize(letters); i = j) {
            while (j < std::ssize(letters) && letters[j] == letters[i]) ++j;
            odd += (j - i) % 2;
        }
        return odd <= k && k <= std::ssize(letters);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s, k) {
  const t = [...s].sort(); let o = 0; A.step('The letters.', A.chars('s', s)); A.step('Sort them.', A.chars('sorted', t)); for (let i = 0, j = 0; i < t.length; i = j) { while (t[j] === t[i]) j++; const d = (j - i) % 2; o += d; A.step(`${t[i]} occurs ${j - i} time${j - i > 1 ? 's' : ''}: ${d ? 'needs its own middle' : 'only pairs'}.`, A.chars('sorted', t, { range: [i, j - 1], hl: { [i]: d ? 'bad' : 'ok' } }), A.vars({ odd: o })); } const r = o <= k && k <= t.length; A.step(`Odd counts: ${o}. Palindromes: ${k}. Letters: ${t.length}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two palindromes', 'k = 2', () => run('annabelle', 2));
""",
        ),
        dict(
            name='Count odd letters',
            idea='Every palindrome can hold at most one letter with an odd count.',
            approach=r"""
**Lower and upper limit.** Each letter with an odd count needs its own palindrome with this letter in the middle, so at least `odd` palindromes are necessary. At most `s.size()` are possible. Every number between works: single letters can be split off, and pairs can be added anywhere. A bitmask holds the parity of all letters.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one integer.
""",
            code=r"""
class KPalindromeStrings {
public:
    bool canConstruct(const std::string& s, int k) {
        int odd = 0;
        for (char c : s) odd ^= 1 << (c - 'a');
        return std::popcount(static_cast<unsigned>(odd)) <= k && k <= std::ssize(s);
    }
};
""",
            trace=r"""
function run(s, k) {
  const O = new Set(); A.step('Switch the parity of a letter each time it occurs.', A.chars('s', s)); [...s].forEach((c, i) => { const o = !O.has(c); if (o) O.add(c); else O.delete(c); A.step(`${c} now occurs an ${o ? 'odd' : 'even'} number of times.`, A.chars('s', s, { hl: { [i]: o ? 'cur' : 'ok' } }), A.arr('odd letters', [...O], { noIdx: true })); }); const r = O.size <= k && k <= s.length; A.step(`Possible are ${Math.max(1, O.size)} to ${s.length} palindromes, asked for ${k}.`, A.vars({ odd: O.size, k, letters: s.length })); A.step(r ? 'It works.' : 'It does not work.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two palindromes', 'k = 2', () => run('annabelle', 2));
A.scenario('Too many odd letters', 'k = 3', () => run('leetcode', 3));
""",
        ),
    ],
)
