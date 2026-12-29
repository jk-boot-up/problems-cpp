"""520. Detect Capital"""

PROBLEM = dict(
    num=520,
    slug='detect-capital',
    title='Detect Capital',
    diff='Easy',
    topic='String',
    spec=r"""
The use of capitals is right if all letters are capitals (`USA`), none is (`leetcode`), or only the first one (`Google`). Return whether `word` is written correctly.

**Example**
```
"USA"  → true
"FlaG" → false
```

**Constraints**
* `1 <= word.length <= 100`
""",
    test=r"""
static DetectCapital solution;

TEST(examples) {
    expectTrue(solution.detectCapitalUse("USA"));
    expectFalse(solution.detectCapitalUse("FlaG"));
    expectTrue(solution.detectCapitalUse("leetcode"));
    expectTrue(solution.detectCapitalUse("Google"));
    expectFalse(solution.detectCapitalUse("mL"));
}
""",
    versions=[
        dict(
            name='Compare with the second letter',
            idea='All letters after the first one must have the same case.',
            approach=r"""
**Stop early.** If the first letter is small, the rest must be small too. Otherwise, all others must have the same case as the second letter. The first contradiction ends the search.

* Time: **O(n)** — at most one pass.
* Space: **O(1)**
""",
            code=r"""
class DetectCapital {
public:
    bool detectCapitalUse(const std::string& word) {
        if (std::ssize(word) == 1) return true;
        bool upper = std::isupper(word[1]);
        if (upper && std::islower(word[0])) return false;
        for (int i = 2; i < std::ssize(word); ++i)
            if (std::isupper(word[i]) != upper) return false;
        return true;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(w) {
  const U = c => c < 'a', u = U(w[1]); A.step('The second letter sets the case for the rest.', A.chars('word', w, { hl: { 1: 'cur' } })); A.step(`${w[1]} is ${u ? 'a capital' : 'small'}, so the rest must be ${u ? 'capitals' : 'small'}.`, A.chars('word', w, { hl: { 1: 'ok' } }), A.vars({ capitals: u })); const b = u && !U(w[0]); A.step(b ? `${w[0]} is small before a capital: wrong.` : `The first letter ${w[0]} is allowed.`, A.chars('word', w, { hl: { 0: b ? 'bad' : 'ok', 1: 'ok' } })); let o = !b; for (let i = 2; o && i < w.length; i++) { o = U(w[i]) === u; A.step(`${w[i]}: ${o ? 'the same case' : 'the other case'}.`, A.chars('word', w, { hl: { 1: 'ok', [i]: o ? 'ok' : 'bad' } })); } A.step(o ? 'Right.' : 'Wrong.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Only the first letter', '"Google"', () => run('Google'));
A.scenario('Capital at the end', '"FlaG"', () => run('FlaG'));
""",
        ),
        dict(
            name='Count the capitals',
            idea='The number of capitals and the first letter are enough to decide.',
            approach=r"""
**Three allowed cases.** Count the capitals: all, zero, or exactly one that stands at the beginning.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class DetectCapital {
public:
    bool detectCapitalUse(const std::string& word) {
        int capitals = 0;
        for (char c : word)
            if (std::isupper(c)) ++capitals;
        return capitals == 0 || capitals == std::ssize(word) || (capitals == 1 && std::isupper(word[0]));
    }
};
""",
            trace=r"""
function run(w) {
  let n = 0; const h = {}; A.step('Count the capitals.', A.chars('word', w)); [...w].forEach((c, i) => { const u = c < 'a'; if (u) { n++; h[i] = 'ok'; } A.step(`${c} is a ${u ? 'capital' : 'small letter'}.`, A.chars('word', w, { hl: { ...h, ...(u ? {} : { [i]: 'cur' }) } }), A.vars({ capitals: n })); }); const f = w[0] < 'a', o = !n || n === w.length || (n === 1 && f); A.step(!n ? 'No capitals: right.' : n === w.length ? 'Only capitals: right.' : o ? 'Only the first letter is a capital: right.' : 'None of the three cases.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Only the first letter', '"Google"', () => run('Google'));
A.scenario('Capital at the end', '"FlaG"', () => run('FlaG'));
A.scenario('All capitals', '"USA"', () => run('USA'));
""",
        ),
    ],
)
