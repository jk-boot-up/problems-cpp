"""784. Letter Case Permutation"""

PROBLEM = dict(
    num=784,
    slug='letter-case-permutation',
    title='Letter Case Permutation',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Each letter of `s` may become lower or upper case. Return all possible strings in any order.

**Example**
```
"a1b2" → ["a1b2","a1B2","A1b2","A1B2"]
"3z4"  → ["3z4","3Z4"]
```

**Constraints**
* `1 <= s.length <= 12`, letters and digits
""",
    test=r"""
static LetterCasePermutation solution;

static void check(const std::string& s, std::vector<std::string> expected) {
    std::vector<std::string> out = solution.letterCasePermutation(s);
    std::sort(out.begin(), out.end());
    std::sort(expected.begin(), expected.end());
    expectEqual(expected, out);
}

TEST(examples) {
    check("a1b2", {"a1b2", "a1B2", "A1b2", "A1B2"});
    check("3z4", {"3z4", "3Z4"});
    check("12", {"12"});
    check("C", {"c", "C"});
}
""",
    versions=[
        dict(
            name='Grow a list',
            idea='Extend all strings built so far by the next character.',
            approach=r"""
**Breadth first.** Start with one empty string. A digit is appended to every string; a letter replaces the list by one with both versions of each string.

* Time: **O(n · 2^k)** — copying all strings.
* Space: **O(n · 2^k)** — the whole list exists all the time.
""",
            code=r"""
class LetterCasePermutation {
public:
    std::vector<std::string> letterCasePermutation(const std::string& s) {
        std::vector<std::string> out = {""};
        for (char c : s) {
            std::vector<std::string> next;
            for (const std::string& t : out) {
                next.push_back(t + static_cast<char>(std::tolower(c)));
                if (std::isalpha(c)) next.push_back(t + static_cast<char>(std::toupper(c)));
            }
            out = std::move(next);
        }
        return out;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(s) {
  let o = ['']; A.step('Start with an empty string.', A.chars('s', s)); [...s].forEach((c, i) => { const l = /[a-z]/i.test(c); o = o.flatMap(t => (l ? [t + c.toLowerCase(), t + c.toUpperCase()] : [t + c])); A.step(l ? `Letter ${c}: the list doubles to ${o.length}.` : `Digit ${c}: append it everywhere.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('strings', o, { noIdx: true })); }); A.step(`${o.length} strings.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Letters and digits', '"a1b2"', () => run('a1b2'));
""",
        ),
        dict(
            name='Backtracking over the letters',
            idea='Every letter doubles the number of results; digits only pass through.',
            approach=r"""
**One array, two choices.** Go through the positions. At a letter, continue once with the lower and once with the upper case; the bit 32 is the only difference between the two. At the end, the array is one result.

* Time: **O(n · 2^k)** — `k` letters, each result is copied.
* Space: **O(n)** — array and recursion, besides the result.
""",
            code=r"""
class LetterCasePermutation {
public:
    std::vector<std::string> letterCasePermutation(const std::string& s) {
        std::vector<std::string> out;
        std::string a = s;
        build(a, 0, out);
        return out;
    }

private:
    void build(std::string& a, int i, std::vector<std::string>& out) {
        if (i == std::ssize(a)) {
            out.push_back(a);
            return;
        }
        build(a, i + 1, out);
        if (!std::isalpha(a[i])) return;
        a[i] ^= 32;
        build(a, i + 1, out);
        a[i] ^= 32;
    }
};
""",
            trace=r"""
function run(s) {
  const o = [], a = [...s]; A.step('Decide the case letter by letter.', A.chars('s', a)); const W = c => (c === c.toLowerCase() ? c.toUpperCase() : c.toLowerCase()); (function f(i) { if (i === a.length) { o.push(a.join('')); A.step(`Complete: "${a.join('')}".`, A.chars('s', a, { hl: Object.fromEntries(a.map((_, k) => [k, 'ok'])) }), A.arr('results', o, { noIdx: true })); return; } f(i + 1); if (!/[a-z]/i.test(a[i])) return; a[i] = W(a[i]); A.step(`Back at position ${i}: change to ${a[i]}.`, A.chars('s', a, { hl: { [i]: 'cur' } }), A.arr('results', o, { noIdx: true })); f(i + 1); a[i] = W(a[i]); })(0); A.step(`${o.length} strings.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Letters and digits', '"a1b2"', () => run('a1b2'));
A.scenario('Three letters', '"xYz"', () => run('xYz'));
""",
        ),
    ],
)
