"""680. Valid Palindrome II"""

PROBLEM = dict(
    num=680,
    slug='valid-palindrome-ii',
    title='Valid Palindrome II',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Return `true` if `s` can be a palindrome after deleting **at most one** character.

**Example**
```
"aba" → true,   "abca" → true (delete 'c'),   "abc" → false
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static ValidPalindromeII solution;

static void checks(const std::string& s, bool expected) { expectEqual(expected, solution.validPalindrome(s)); }

TEST(checksTable) {
    checks("aba", true);
    checks("abca", true);
    checks("abc", false);
    checks("deeee", true);
    checks("cbbcc", true);
}
""",
    versions=[
        dict(
            name='Delete each letter once',
            idea='Test the text itself and all texts with one letter less.',
            approach=r"""
**Brute force.** Build each shortened text and compare it with its reverse.

* Time: **O(n²)** — `n` texts with a comparison each.
* Space: **O(n)** — one shortened text.
""",
            code=r"""
class ValidPalindromeII {
public:
    bool validPalindrome(const std::string& s) {
        if (isPalindrome(s)) return true;
        for (int i = 0; i < std::ssize(s); ++i)
            if (isPalindrome(s.substr(0, i) + s.substr(i + 1))) return true;
        return false;
    }

private:
    bool isPalindrome(const std::string& text) { return std::string(text.rbegin(), text.rend()) == text; }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const p = t => t === [...t].reverse().join(''); const o = p(s); A.step('First test the whole text.', A.chars('s', s)); A.step(o ? `${s} is a palindrome.` : `${s} is no palindrome.`, A.chars('s', s), A.text('reversed', [...s].reverse().join(''))); if (o) { A.step('No deletion is needed.', A.vars({ deleted: 0 })); A.step('Possible.', A.text('Result', true, 'ok')); return; } for (let i = 0; i < s.length; i++) { const t = s.slice(0, i) + s.slice(i + 1), q = p(t); A.step(`Without ${s[i]} at ${i}: ${t} is ${q ? 'a' : 'no'} palindrome.`, A.chars('s', s, { hl: { [i]: q ? 'ok' : 'bad' } }), A.text('text', t, q ? 'ok' : 'bad')); if (q) { A.step('Possible.', A.text('Result', true, 'ok')); return; } } A.step('No deletion helps.', A.text('Result', false, 'bad'));
}
A.scenario('One deletion', '"abca"', () => run('abca'));
A.scenario('Impossible', '"abc"', () => run('abc'));
A.scenario('Already a palindrome', '"aba"', () => run('aba'));
""",
        ),
        dict(
            name='Two pointers with one skip',
            idea='Compare from both ends; at the first mismatch, try skipping either the left or the right character.',
            approach=r"""
**One chance.** Move inward while the ends match. At the first mismatch, the answer is whether `s[l+1..r]` or `s[l..r-1]` is a palindrome.

* Time: **O(n)** — at most two extra linear checks.
* Space: **O(1)** — indices only.
""",
            code=r"""
class ValidPalindromeII {
public:
    bool validPalindrome(const std::string& s) {
        for (int l = 0, r = std::ssize(s) - 1; l < r; ++l, --r) {
            if (s[l] != s[r]) return isPalindrome(s, l + 1, r) || isPalindrome(s, l, r - 1);
        }
        return true;
    }

private:
    static bool isPalindrome(const std::string& s, int l, int r) {
        while (l < r) {
            if (s[l++] != s[r--]) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(s) {
  const pal = (l, r) => { while (l < r) if (s[l++] !== s[r--]) return false; return true; };
  for (let l = 0, r = s.length - 1; l < r; l++, r--) {
    if (s[l] === s[r]) { A.step(`'${s[l]}' = '${s[r]}'. Move inward.`, A.chars('s', s, { hl: { [l]: 'ok', [r]: 'ok' } })); continue; }
    const a = pal(l + 1, r), b = pal(l, r - 1);
    A.step(`'${s[l]}' ≠ '${s[r]}'. Try deleting the left one: ${a ? 'palindrome' : 'no'}. Try deleting the right one: ${b ? 'palindrome' : 'no'}.`, A.chars('s', s, { hl: { [l]: 'bad', [r]: 'bad' } }), A.text('Result', String(a || b), a || b ? 'ok' : 'bad'));
    return;
  }
  A.step('Already a palindrome.', A.text('Result', 'true', 'ok'));
}
A.scenario('One deletion', 's = "abca"', () => run('abca'));
""",
        ),
    ],
)
