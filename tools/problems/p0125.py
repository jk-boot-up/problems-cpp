"""125. Valid Palindrome"""

PROBLEM = dict(
    num=125,
    slug='valid-palindrome',
    title='Valid Palindrome',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
A phrase is a **palindrome** if, after lower-casing it and removing every non-alphanumeric character, it reads the same
forward and backward. Return `true` if `s` is a palindrome.

**Example 1**
```
Input:  s = "A man, a plan, a canal: Panama"
Output: true
```

**Example 2**
```
Input:  s = "race a car"
Output: false
```

**Example 3**
```
Input:  s = " "
Output: true
```

**Constraints**
* `1 <= s.length <= 2 * 10^5`, printable ASCII.
""",
    test=r"""
static ValidPalindrome solution;

TEST(sentencePalindrome) { expectTrue(solution.isPalindrome("A man, a plan, a canal: Panama")); }

TEST(notPalindrome) { expectFalse(solution.isPalindrome("race a car")); }

TEST(onlySpaces) { expectTrue(solution.isPalindrome(" ")); }

TEST(digitsMatter) { expectFalse(solution.isPalindrome("0P")); }
""",
    versions=[
        dict(
            name='Clean and reverse',
            idea='Build the text without other characters and compare it with its reverse.',
            approach=r"""
**Direct translation.** Keep only letters and digits in lower case. The rest is a comparison of two strings.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the cleaned and the reversed text.
""",
            code=r"""
class ValidPalindrome {
public:
    bool isPalindrome(const std::string& s) {
        std::string clean;
        for (char c : s)
            if (std::isalnum(c)) clean += static_cast<char>(std::tolower(c));
        std::string text = clean;
        std::reverse(clean.begin(), clean.end());
        return text == clean;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const t = s.toLowerCase().replace(/[^a-z0-9]/g, ''), r = [...t].reverse().join(''), o = t === r; A.step('The original text.', A.chars('s', s)); A.step('Mark all letters and digits.', A.chars('s', s, { hl: Object.fromEntries([...s].map((c, i) => [i, /[a-z0-9]/i.test(c) ? 'ok' : 'bad'])) })); A.step('Keep only them, in lower case.', A.chars('clean', t)); const h = Object.fromEntries([...t].map((c, i) => [i, c === r[i] ? 'ok' : 'bad'])); A.step('Reverse the text and compare.', A.chars('clean', t, { hl: h }), A.chars('reversed', r, { hl: h })); A.step(o ? 'Both are equal.' : 'They are different.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Sentence', 'Was it a cat, I saw?', () => run('Was it a cat, I saw?'));
A.scenario('Not a palindrome', 'race a car', () => run('race a car'));
""",
        ),
        dict(
            name='Two pointers',
            idea='Two pointers move inward, skipping non-alphanumerics and comparing letters case-insensitively.',
            approach=r"""
**Two pointers.** `l` starts at 0 and `r` at the end. Skip characters that are not letters or digits. Compare
`toLowerCase(s[l])` with `toLowerCase(s[r])`; on mismatch return `false`; otherwise move both inward.

* Time: **O(n)** — each character is visited at most once.
* Space: **O(1)** — no cleaned copy of the string.
""",
            code=r"""
class ValidPalindrome {
public:
    bool isPalindrome(const std::string& s) {
        int l = 0, r = std::ssize(s) - 1;
        while (l < r) {
            while (l < r && !std::isalnum(s[l])) ++l;
            while (l < r && !std::isalnum(s[r])) --r;
            if (static_cast<char>(std::tolower(s[l])) != static_cast<char>(std::tolower(s[r]))) {
                return false;
            }
            ++l;
            --r;
        }
        return true;
    }
};
""",
            trace=r"""
const isAN = c => /[a-z0-9]/i.test(c);
function run(s) {
  const shown = [...s].map(c => (c === ' ' ? '␣' : c));
  let l = 0, r = s.length - 1;
  const done = [];
  A.step('Two pointers start at both ends and move inward, ignoring punctuation and case.', A.arr('s', shown, { ptr: [[l, 'l'], [r, 'r']], hl: shown.map((c, t) => [t, isAN(s[t]) ? '' : 'dim']) }));
  while (l < r) {
    while (l < r && !isAN(s[l])) l++;
    while (l < r && !isAN(s[r])) r--;
    const base = shown.map((c, t) => [t, isAN(s[t]) ? '' : 'dim']).concat(done);
    if (s[l].toLowerCase() !== s[r].toLowerCase()) { A.step(`'${s[l]}' and '${s[r]}' differ, so this is not a palindrome.`, A.arr('s', shown, { ptr: [[l, 'l'], [r, 'r']], hl: base.concat([[l, 'bad'], [r, 'bad']]) }), A.text('Result', 'false', 'bad')); return; }
    A.step(`'${s[l]}' and '${s[r]}' match, ignoring case. Move both inward.`, A.arr('s', shown, { ptr: [[l, 'l'], [r, 'r']], hl: base.concat([[l, 'cur'], [r, 'cur']]) }));
    done.push([l, 'ok'], [r, 'ok']); l++; r--;
  }
  A.step('The pointers met without a mismatch, so it is a palindrome.', A.arr('s', shown, { hl: shown.map((c, t) => [t, isAN(s[t]) ? 'ok' : 'dim']) }), A.text('Result', 'true', 'ok'));
}
A.scenario('Sentence palindrome', 's = "Was it a cat, I saw?"', () => run('Was it a cat, I saw?'));
A.scenario('Not a palindrome', 's = "race a car"', () => run('race a car'));
""",
        ),
    ],
)
