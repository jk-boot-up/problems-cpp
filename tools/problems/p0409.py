"""409. Longest Palindrome"""

PROBLEM = dict(
    num=409,
    slug='longest-palindrome',
    title='Longest Palindrome',
    diff='Easy',
    topic='Hash Map',
    spec=r"""
Given a string of upper- and lower-case letters, return the length of the longest palindrome that can be **built** from those letters.
Letters are case-sensitive (`"Aa"` is not a palindrome).

**Example**
```
"abccccdd" → 7   ("dccaccd")
"a"        → 1
```

**Constraints**
* `1 <= s.length <= 2000`
""",
    test=r"""
static LongestPalindrome solution;

static void length(const std::string& s, int expected) { expectEqual(expected, solution.longestPalindrome(s)); }

TEST(lengthTable) {
    length("abccccdd", 7);
    length("a", 1);
    length("Aa", 1);
    length("bb", 2);
    length("ccc", 3);
    length("abc", 1);
    length("aabbccdd", 8);
}
""",
    versions=[
        dict(
            name='Count letters',
            idea='Use every pair of equal letters, plus one odd letter in the middle if there is any.',
            approach=r"""
**Pairs plus a centre.** Count each letter. A palindrome can use `count / 2 * 2` copies of every letter (mirrored pairs), and one more
letter in the middle if any count is odd.

* Time: **O(n)** — one pass over the letters; the counters have a fixed size.
* Space: **O(1)** — 128 counters.
""",
            code=r"""
class LongestPalindrome {
public:
    int longestPalindrome(const std::string& s) {
        std::vector<int> count(128);
        for (char c : s) ++count[c];
        int length = 0;
        bool odd = false;
        for (int c : count) {
            length += c / 2 * 2;
            if (c % 2 == 1) odd = true;
        }
        return length + (odd ? 1 : 0);
    }
};
""",
            trace=r"""
function run(s) {
  const cnt = {}; [...s].forEach(c => (cnt[c] = (cnt[c] || 0) + 1));
  A.step('Count every letter.', A.chars('s', s), A.map('counts', cnt));
  let len = 0, odd = false;
  Object.entries(cnt).forEach(([c, n]) => { len += Math.floor(n / 2) * 2; if (n % 2) odd = true; A.step(`'${c}' × ${n}: use ${Math.floor(n / 2) * 2} as mirrored pairs${n % 2 ? '; one is left over' : ''}.`, A.map('counts', cnt), A.vars({ length: len, oddLeft: odd })); });
  A.step(odd ? `A leftover letter can sit in the middle: ${len} + 1 = ${len + 1}.` : `No leftover letter: ${len}.`, A.text('Result', len + (odd ? 1 : 0), 'ok'));
}
A.scenario('Classic', '"abccccdd"', () => run('abccccdd'));
""",
        ),
        dict(
            name='Set of open letters',
            idea='Every second occurrence completes a pair.',
            approach=r"""
**Pairs directly.** A letter waits in the set until the same letter comes again; then both are used, one on each side. One letter that is still waiting can stand in the middle.

* Time: **O(n)** — one set access per letter.
* Space: **O(1)** — at most 52 different letters.
""",
            code=r"""
class LongestPalindrome {
public:
    int longestPalindrome(const std::string& s) {
        MyHashSet<char> open;
        int length = 0;
        for (char c : s) {
            if (open.insert(c)) continue;
            open.erase(c);
            length += 2;
        }
        return open.empty() ? length : length + 1;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const S = new Set(); let l = 0; A.step('Search pairs of equal letters.', A.chars('s', s)); [...s].forEach((c, i) => { const h = S.has(c); if (h) { S.delete(c); l += 2; } else S.add(c); A.step(h ? `${c} completes a pair.` : `${c} waits for a partner.`, A.chars('s', s, { hl: { [i]: h ? 'ok' : 'cur' } }), A.hashTable('open', S, h ? {} : { hl: c }), A.vars({ length: l })); }); if (S.size) { l++; A.step(`One waiting letter goes to the middle: ${l}.`, A.hashTable('open', S), A.vars({ length: l })); } else A.step('No letter is left for the middle.', A.vars({ length: l })); A.step(`${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Letter in the middle', '"abccccdd"', () => run('abccccdd'));
A.scenario('Only pairs', '"abab"', () => run('abab'));
""",
        ),
    ],
)
