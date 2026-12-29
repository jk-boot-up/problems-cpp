"""1832. Check if the Sentence Is Pangram"""

PROBLEM = dict(
    num=1832,
    slug='check-if-the-sentence-is-pangram',
    title='Check if the Sentence Is Pangram',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return whether `sentence` contains every letter from `a` to `z` at least once.

**Example**
```
"thequickbrownfoxjumpsoverthelazydog" → true
"leetcode"                            → false
```

**Constraints**
* `1 <= sentence.length <= 1000`, lowercase letters
""",
    test=r"""
static Pangram solution;

TEST(examples) {
    expectTrue(solution.checkIfPangram("thequickbrownfoxjumpsoverthelazydog"));
    expectFalse(solution.checkIfPangram("leetcode"));
    expectTrue(solution.checkIfPangram("abcdefghijklmnopqrstuvwxyz"));
}
""",
    versions=[
        dict(
            name='Search each letter',
            idea='Look for all 26 letters one after another.',
            approach=r"""
**26 searches.** `indexOf` stops at the first occurrence; the first missing letter ends the check.

* Time: **O(26 · n)** — at most 26 passes.
* Space: **O(1)**
""",
            code=r"""
class Pangram {
public:
    bool checkIfPangram(const std::string& sentence) {
        for (char c = 'a'; c <= 'z'; ++c)
            if (static_cast<int>(sentence.find(c)) < 0) return false;
        return true;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  A.step('Search the letters from a to z.', A.chars('sentence', s)); for (const c of 'abcdefghijklmnopqrstuvwxyz') { const i = s.indexOf(c); A.step(i < 0 ? `${c} does not occur.` : `${c} is at index ${i}.`, A.chars('sentence', s, { hl: { [i]: 'ok' } })); if (i < 0) { A.step('Not a pangram.', A.text('Result', false, 'bad')); return; } } A.step('Every letter occurs.', A.text('Result', true, 'ok'));
}
A.scenario('Stops early', '"abcdxyz"', () => run('abcdxyz'));
A.scenario('Pangram', 'the quick brown fox', () => run('thequickbrownfoxjumpsoverthelazydog'));
""",
        ),
        dict(
            name='One bit per letter',
            idea='Set a bit for each letter; in the end, all 26 must be set.',
            approach=r"""
**Bit mask.** Setting a bit twice changes nothing, so an `int` is a perfect set for 26 letters. Compare with `2^26 - 1`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one number.
""",
            code=r"""
class Pangram {
public:
    bool checkIfPangram(const std::string& sentence) {
        int seen = 0;
        for (char c : sentence) seen |= 1 << (c - 'a');
        return seen == (1 << 26) - 1;
    }
};
""",
            trace=r"""
function run(s) {
  const Z = [...'abcdefghijklmnopqrstuvwxyz'], S = new Set(); const V = c => A.chars('letters', Z, { hl: Object.fromEntries(Z.map((x, i) => [i, x === c ? 'cur' : S.has(x) ? 'ok' : ''])) }); A.step('Every letter has its own bit.', A.chars('sentence', s), V()); [...s].forEach((c, i) => { const n = !S.has(c); S.add(c); if (n) A.step(`${c} is new: ${S.size} of 26.`, A.chars('sentence', s, { hl: { [i]: 'cur' } }), V(c)); }); const o = S.size === 26; A.step(o ? 'All bits are set.' : `Missing: ${Z.filter(c => !S.has(c)).join(' ')}.`, V(), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Pangram', 'the quick brown fox', () => run('thequickbrownfoxjumpsoverthelazydog'));
A.scenario('Letters missing', '"leetcode"', () => run('leetcode'));
""",
        ),
    ],
)
