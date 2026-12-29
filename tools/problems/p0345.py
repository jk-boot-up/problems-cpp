"""345. Reverse Vowels of a String"""

PROBLEM = dict(
    num=345,
    slug='reverse-vowels-of-a-string',
    title='Reverse Vowels of a String',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Reverse only the vowels (`a, e, i, o, u` in either case) of `s`.

**Example**
```
"IceCreAm" → "AceCreIm",   "leetcode" → "leotcede"
```

**Constraints**
* `1 <= s.length <= 3 * 10^5`; printable ASCII.
""",
    test=r"""
static ReverseVowels solution;

static void reverses(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.reverseVowels(s));
}

TEST(reversesTable) {
    reverses("IceCreAm", "AceCreIm");
    reverses("leetcode", "leotcede");
    reverses("xyz", "xyz");
}
""",
    versions=[
        dict(
            name='Collect the vowels',
            idea='Take all vowels out and put them back in opposite order.',
            approach=r"""
**Stack.** The first pass pushes all vowels. In the second pass, every place with a vowel gets the top of the stack, which is the last one not used yet.

* Time: **O(n)** — two passes.
* Space: **O(n)** — stack and result.
""",
            code=r"""
class ReverseVowels {
public:
    std::string reverseVowels(const std::string& s) {
        std::stack<char> vowels;
        for (char c : s)
            if (isVowel(c)) vowels.push(c);
        std::string out;
        for (char c : s) out += isVowel(c) ? takeTop(vowels) : c;
        return out;
    }

private:
    bool isVowel(char c) { return static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0; }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const S = [], v = c => 'aeiouAEIOU'.includes(c); A.step('First collect the vowels.', A.chars('s', s)); [...s].forEach((c, i) => { if (!v(c)) return; S.push(c); A.step(`Push ${c}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('vowels', S.slice())); }); let o = ''; [...s].forEach((c, i) => { const w = v(c), x = w ? S.pop() : c; o += x; A.step(w ? `${c} is replaced by ${x}.` : `${c} stays.`, A.chars('s', s, { hl: { [i]: w ? 'ok' : 'sel' } }), A.chars('result', o), A.stack('vowels', S.slice())); }); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Four vowels', '"leetcode"', () => run('leetcode'));
A.scenario('Large and small letters', '"IceCreAm"', () => run('IceCreAm'));
""",
        ),
        dict(
            name='Two pointers',
            idea='Two pointers move inward, skipping consonants, and swap each pair of vowels they stop on.',
            approach=r"""
**Swap vowels from both ends.** Move `l` right and `r` left until each points at a vowel, swap, repeat.

* Time: **O(n)** — each character is visited once.
* Space: **O(n)** — the character array.
""",
            code=r"""
class ReverseVowels {
    static bool vowel(char c) { return static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0; }

public:
    std::string reverseVowels(const std::string& s) {
        std::string a = s;
        for (int l = 0, r = std::ssize(a) - 1; l < r;) {
            if (!vowel(a[l])) ++l;
            else if (!vowel(a[r])) --r;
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
  const a = [...s], v = c => 'aeiouAEIOU'.includes(c);
  for (let l = 0, r = a.length - 1; l < r;) {
    if (!v(a[l])) { l++; continue; } if (!v(a[r])) { r--; continue; }
    [a[l], a[r]] = [a[r], a[l]];
    A.step(`Swap the vowels at ${l} and ${r}.`, A.chars('s', a.join(''), { ptr: [[l, 'l'], [r, 'r']], hl: { [l]: 'ok', [r]: 'ok' } }));
    l++; r--;
  }
  A.step(`Result: "${a.join('')}".`, A.text('Result', a.join(''), 'ok'));
}
A.scenario('leetcode', 's = "leetcode"', () => run('leetcode'));
""",
        ),
    ],
)
