"""917. Reverse Only Letters"""

PROBLEM = dict(
    num=917,
    slug='reverse-only-letters',
    title='Reverse Only Letters',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Reverse the letters of `s`; all other characters keep their places.

**Example**
```
"ab-cd"                → "dc-ba"
"a-bC-dEf-ghIj"        → "j-Ih-gfE-dCba"
"Test1ng-Leet=code-Q!" → "Qedo1ct-eeLg=ntse-T!"
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static ReverseOnlyLetters solution;

TEST(examples) {
    expectEqual("dc-ba", solution.reverseOnlyLetters("ab-cd"));
    expectEqual("j-Ih-gfE-dCba", solution.reverseOnlyLetters("a-bC-dEf-ghIj"));
    expectEqual("Qedo1ct-eeLg=ntse-T!", solution.reverseOnlyLetters("Test1ng-Leet=code-Q!"));
    expectEqual("7_28]", solution.reverseOnlyLetters("7_28]"));
}
""",
    versions=[
        dict(
            name='Stack of letters',
            idea='Collect the letters and take them back in reverse order.',
            approach=r"""
**Two passes.** Push all letters. Then rebuild the string: a symbol is copied, a letter is replaced by the top of the stack.

* Time: **O(n)** — two passes.
* Space: **O(n)** — stack and result.
""",
            code=r"""
class ReverseOnlyLetters {
public:
    std::string reverseOnlyLetters(const std::string& s) {
        std::stack<char> letters;
        for (char c : s)
            if (std::isalpha(c)) letters.push(c);
        std::string out;
        for (char c : s) out += std::isalpha(c) ? takeTop(letters) : c;
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const L = c => /[a-z]/i.test(c), t = [...s].filter(L); let o = ''; A.step('Push all letters.', A.chars('s', s), A.stack('letters', t)); [...s].forEach((c, i) => { o += L(c) ? t.pop() : c; A.step(L(c) ? `A letter: write ${o.at(-1)} from the stack.` : `Copy ${c}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('letters', t), A.chars('result', o, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.text('Result', o, 'ok'));
}
A.scenario('One hyphen', '"ab-cd"', () => run('ab-cd'));
""",
        ),
        dict(
            name='Swap from both ends',
            idea='Both pointers skip everything that is not a letter.',
            approach=r"""
**Two pointers.** If the left character is not a letter, move right; if the right one is not a letter, move left. Otherwise swap both.

* Time: **O(n)** — each position is passed once.
* Space: **O(n)** — the character array.
""",
            code=r"""
class ReverseOnlyLetters {
public:
    std::string reverseOnlyLetters(const std::string& s) {
        std::string a = s;
        for (int l = 0, r = std::ssize(a) - 1; l < r;) {
            if (!std::isalpha(a[l])) ++l;
            else if (!std::isalpha(a[r])) --r;
            else {
                char t = a[l];
                a[l++] = a[r];
                a[r--] = t;
            }
        }
        return a;
    }
};
""",
            trace=r"""
function run(s) {
  const a = [...s], L = c => /[a-z]/i.test(c); let l = 0, r = a.length - 1; A.step('One pointer at each end.', A.chars('s', a, { hl: { [l]: 'cur', [r]: 'alt' } })); while (l < r) { if (!L(a[l])) { A.step(`${a[l]} is not a letter: skip it on the left.`, A.chars('s', a, { hl: { [l]: 'bad', [r]: 'alt' } })); l++; } else if (!L(a[r])) { A.step(`${a[r]} is not a letter: skip it on the right.`, A.chars('s', a, { hl: { [l]: 'cur', [r]: 'bad' } })); r--; } else { [a[l], a[r]] = [a[r], a[l]]; A.step(`Swap ${a[r]} and ${a[l]}.`, A.chars('s', a, { hl: { [l]: 'ok', [r]: 'ok' } })); l++; r--; } } A.step('The pointers met.', A.text('Result', a.join(''), 'ok'));
}
A.scenario('One hyphen', '"ab-cd"', () => run('ab-cd'));
A.scenario('Several symbols', '"a-bC-dEf!"', () => run('a-bC-dEf!'));
""",
        ),
    ],
)
