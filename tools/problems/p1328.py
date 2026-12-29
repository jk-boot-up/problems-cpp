"""1328. Break a Palindrome"""

PROBLEM = dict(
    num=1328,
    slug='break-a-palindrome',
    title='Break a Palindrome',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Replace exactly one character of a palindrome so that it is no palindrome any more and is as small as possible (alphabetically). Return it, or `""` if that is impossible.

**Example**
```
"abccba" → "aaccba"
"a"      → ""
```

**Constraints**
* `1 <= palindrome.length <= 1000`
""",
    test=r"""
static BreakPalindrome solution;

TEST(examples) {
    expectEqual("aaccba", solution.breakPalindrome("abccba"));
    expectEqual("", solution.breakPalindrome("a"));
    expectEqual("ab", solution.breakPalindrome("aa"));
    expectEqual("abb", solution.breakPalindrome("aba"));
}
""",
    versions=[
        dict(
            name='Try every replacement',
            idea='Test all positions with all letters and keep the smallest result that is no palindrome.',
            approach=r"""
**Brute force.** Only the letters `a` and `b` can lead to the smallest result, so two letters per position are enough.

* Time: **O(n²)** — 2n candidates, each compared in O(n).
* Space: **O(n)** — a candidate.
""",
            code=r"""
class BreakPalindrome {
public:
    std::string breakPalindrome(const std::string& palindrome) {
        std::string best = "";
        for (int i = 0; i < std::ssize(palindrome); ++i) {
            for (char c = 'a'; c <= 'b'; ++c) {
                std::string b = palindrome;
                b[i] = c;
                std::string s = b;
                std::reverse(b.begin(), b.end());
                if (s == b) continue;
                if (best.empty() || s.compare(best) < 0) best = s;
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let b = ''; A.step("Try 'a' and 'b' at every position.", A.chars('palindrome', s)); for (let i = 0; i < s.length; i++) for (const c of 'ab') { const r = s.slice(0, i) + c + s.slice(i + 1), p = r === [...r].reverse().join(''), w = !p && (!b || r < b); if (w) b = r; A.step(`"${r}": ${p ? 'still a palindrome' : w ? 'smallest so far' : 'not smaller'}.`, A.chars('new', r, { hl: { [i]: p ? 'bad' : w ? 'ok' : 'cur' } }), A.vars({ best: b || '–' })); } A.step(`Result: "${b}".`, A.text('Result', b, 'ok'));
}
A.scenario('Short word', '"aba"', () => run('aba'));
""",
        ),
        dict(
            name='First letter that is not a',
            idea='Turn the first letter of the left half that is not an a into an a; if there is none, make the last letter a b.',
            approach=r"""
**Improve as far left as possible.** The first letter that is not `a` should become `a`; because it is in the left half, its mirror image differs now. The middle letter cannot help, since changing it keeps the palindrome. If the left half is all `a`, the smallest harm is to change the last letter to `b`.

* Time: **O(n)** — half a pass.
* Space: **O(n)** — the result.
""",
            code=r"""
class BreakPalindrome {
public:
    std::string breakPalindrome(const std::string& palindrome) {
        std::string c = palindrome;
        if (std::ssize(c) == 1) return "";
        for (int i = 0; i < std::ssize(c) / 2; ++i) {
            if (c[i] == 'a') continue;
            c[i] = 'a';
            return c;
        }
        c.back() = 'b';
        return c;
    }
};
""",
            trace=r"""
function run(s) {
  const h = s.length >> 1; A.step(`Look at the left half, ${h} letters.`, A.chars('palindrome', s, { range: [0, h - 1] })); for (let i = 0; i < h; i++) { if (s[i] === 'a') { A.step(`Position ${i} is 'a' already: it cannot get smaller.`, A.chars('palindrome', s, { hl: { [i]: 'sel' } })); continue; } A.step(`'${s[i]}' at ${i} can become 'a'. Its partner at ${s.length - 1 - i} stays '${s[i]}'.`, A.chars('palindrome', s, { hl: { [i]: 'cur', [s.length - 1 - i]: 'alt' } })); const r = s.slice(0, i) + 'a' + s.slice(i + 1); A.step('The result is smaller and no palindrome.', A.chars('new', r, { hl: { [i]: 'ok' } })); A.step(`Result: "${r}".`, A.text('Result', r, 'ok')); return; } const r = s.slice(0, -1) + 'b'; A.step("The left half is all 'a': change the last letter to 'b'.", A.chars('new', r, { hl: { [s.length - 1]: 'ok' } })); A.step(`Result: "${r}".`, A.text('Result', r, 'ok'));
}
A.scenario('Change a letter to a', '"abccba"', () => run('abccba'));
A.scenario('Only the middle differs', '"aabaa"', () => run('aabaa'));
""",
        ),
    ],
)
