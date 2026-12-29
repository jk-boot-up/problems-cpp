"""242. Valid Anagram"""

PROBLEM = dict(
    num=242,
    slug='valid-anagram',
    title='Valid Anagram',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Return `true` if `t` is an **anagram** of `s`: it uses exactly the same letters, the same number of times, in any order.

**Example 1**
```
Input:  s = "anagram", t = "nagaram"
Output: true
```

**Example 2**
```
Input:  s = "rat", t = "car"
Output: false
```

**Constraints**
* `1 <= s.length, t.length <= 5 * 10^4`; lowercase letters.

**Follow-up:** what if the inputs contain Unicode characters? (Use a hash map instead of a fixed array.)
""",
    test=r"""
static ValidAnagram solution;

static void checks(const std::string& s, const std::string& t, bool expected) {
    expectEqual(expected, solution.isAnagram(s, t));
}

TEST(checksTable) {
    checks("anagram", "nagaram", true);
    checks("rat", "car", false);
    checks("a", "ab", false);
    checks("listen", "silent", true);
}
""",
    versions=[
        dict(
            name='Sort both strings',
            idea='Anagrams become identical strings once their letters are sorted.',
            approach=r"""
**Sort and compare.** Sort the characters of both strings and compare the arrays.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the character arrays.
""",
            code=r"""
class ValidAnagram {
public:
    bool isAnagram(const std::string& s, const std::string& t) {
        std::string a = s;
        std::string b = t;
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        return a == b;
    }
};
""",
            tc='nlogn',
            trace=r"""
function run(s, t) {
  const a = [...s].sort(), b = [...t].sort();
  A.step('Sort the letters of both strings.', A.chars('s', s), A.chars('t', t));
  A.step('Compare the sorted letters position by position.', A.arr('sorted s', a, { hl: a.map((c, i) => [i, c === b[i] ? 'ok' : 'bad']) }), A.arr('sorted t', b, { hl: b.map((c, i) => [i, c === a[i] ? 'ok' : 'bad']) }));
  const eq = a.join('') === b.join('');
  A.step(eq ? 'They are identical, so these are anagrams.' : 'They differ, so these are not anagrams.', A.text('Result', String(eq), eq ? 'ok' : 'bad'));
}
A.scenario('Anagrams', 's = "anagram", t = "nagaram"', () => run('anagram', 'nagaram'));
A.scenario('Not anagrams', 's = "rat", t = "car"', () => run('rat', 'car'));
""",
        ),
        dict(
            name='Letter counts',
            idea='Two strings are anagrams exactly when every letter appears the same number of times in both.',
            approach=r"""
**Counting.** Add 1 for each letter of `s`, subtract 1 for each letter of `t`. All 26 counters end at zero exactly for anagrams.

* Time: **O(n)** — one pass over each string.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class ValidAnagram {
public:
    bool isAnagram(const std::string& s, const std::string& t) {
        if (std::ssize(s) != std::ssize(t)) return false;
        std::vector<int> count(26);
        for (int i = 0; i < std::ssize(s); ++i) {
            ++count[s[i] - 'a'];
            --count[t[i] - 'a'];
        }
        for (int c : count) {
            if (c != 0) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(s, t) {
  const cnt = new Map();
  A.step('Add one for each letter of s, subtract one for each letter of t.', A.chars('s', s), A.chars('t', t), A.map('count', cnt));
  for (let i = 0; i < Math.max(s.length, t.length); i++) {
    if (i < s.length) cnt.set(s[i], (cnt.get(s[i]) || 0) + 1);
    if (i < t.length) cnt.set(t[i], (cnt.get(t[i]) || 0) - 1);
    A.step(`+1 for '${s[i] ?? '-'}', −1 for '${t[i] ?? '-'}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('t', t, { hl: { [i]: 'cur' } }), A.map('count', cnt));
  }
  const bad = [...cnt].filter(([, v]) => v !== 0);
  A.step(bad.length ? `'${bad[0][0]}' has count ${bad[0][1]}, not zero, so these are not anagrams.` : 'Every count is zero, so these are anagrams.', A.map('count', cnt), A.text('Result', String(!bad.length), bad.length ? 'bad' : 'ok'));
}
A.scenario('Anagrams', 's = "anagram", t = "nagaram"', () => run('anagram', 'nagaram'));
A.scenario('Not anagrams', 's = "rat", t = "car"', () => run('rat', 'car'));
""",
        ),
    ],
)
