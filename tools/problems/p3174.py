"""3174. Clear Digits"""

PROBLEM = dict(
    num=3174,
    slug='clear-digits',
    title='Clear Digits',
    diff='Easy',
    topic='Stack',
    spec=r"""
Repeatedly delete the first digit together with the closest non-digit on its left, until no digit is left. Return the result.

**Example**
```
"abc"  → "abc"
"cb34" → ""
```

**Constraints**
* `1 <= s.length <= 100`; every digit has a partner
""",
    test=r"""
static ClearDigits solution;

TEST(examples) {
    expectEqual("abc", solution.clearDigits("abc"));
    expectEqual("", solution.clearDigits("cb34"));
    expectEqual("ae", solution.clearDigits("ab1cd23e"));
}
""",
    versions=[
        dict(
            name='Delete step by step',
            idea='Search the first digit again and again and delete it with the character before it.',
            approach=r"""
**Literal simulation.** Before the first digit there are only letters, so its partner is directly on its left. Each deletion shifts the rest.

* Time: **O(n²)** — a search and a shift per digit.
* Space: **O(n)** — the changing text.
""",
            code=r"""
class ClearDigits {
public:
    std::string clearDigits(const std::string& s) {
        std::string text = s;
        for (int i = 0; i < std::ssize(text);) {
            if (std::isdigit(text[i])) {
                text.erase(i - 1, 2);
                i = 0;
            } else ++i;
        }
        return text;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  A.step('Search the first digit.', A.chars('text', s)); for (;;) { const i = [...s].findIndex(c => c >= '0' && c <= '9'); if (i < 0) break; A.step(`First digit ${s[i]} at ${i}, partner ${s[i - 1]}.`, A.chars('text', s, { hl: { [i]: 'bad', [i - 1]: 'bad' } })); s = s.slice(0, i - 1) + s.slice(i + 1); A.step('Delete both.', A.chars('text', s)); } A.step(`No digit left: "${s}".`, A.text('Result', s || '""', 'ok'));
}
A.scenario('Some letters remain', '"ab1cd23e"', () => run('ab1cd23e'));
A.scenario('Nothing remains', '"cb34"', () => run('cb34'));
""",
        ),
        dict(
            name='Digits pop letters',
            idea='The closest letter on the left is the last one that is still there.',
            approach=r"""
**Stack of letters.** Push letters; a digit removes the top. A `std::string` is the stack and the result at the same time.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the letters.
""",
            code=r"""
class ClearDigits {
public:
    std::string clearDigits(const std::string& s) {
        std::string letters;
        for (char c : s) {
            if (std::isdigit(c)) letters.pop_back();
            else letters += c;
        }
        return letters;
    }
};
""",
            trace=r"""
function run(s) {
  const S = []; A.step('Letters go onto the stack.', A.chars('s', s), A.stack('letters', S)); [...s].forEach((c, i) => { const d = c >= '0' && c <= '9'; let t = `Push ${c}.`; if (d) t = `Digit ${c} removes ${S.pop()}.`; else S.push(c); A.step(t, A.chars('s', s, { hl: { [i]: d ? 'bad' : 'ok' } }), A.stack('letters', S)); }); A.step(`Result: "${S.join('')}".`, A.text('Result', S.join('') || '""', 'ok'));
}
A.scenario('Some letters remain', '"ab1cd23e"', () => run('ab1cd23e'));
A.scenario('Nothing remains', '"cb34"', () => run('cb34'));
""",
        ),
    ],
)
