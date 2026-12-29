"""387. First Unique Character in a String"""

PROBLEM = dict(
    num=387,
    slug='first-unique-character-in-a-string',
    title='First Unique Character in a String',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return the index of the first character of `s` that does not repeat, or `-1`.

**Example**
```
"leetcode" → 0,   "loveleetcode" → 2,   "aabb" → -1
```

**Constraints**
* `1 <= s.length <= 10^5`; lowercase letters.
""",
    test=r"""
static FirstUniqueCharacter solution;

static void finds(const std::string& s, int expected) { expectEqual(expected, solution.firstUniqChar(s)); }

TEST(findsTable) {
    finds("leetcode", 0);
    finds("loveleetcode", 2);
    finds("aabb", -1);
}
""",
    versions=[
        dict(
            name='First equals last',
            idea='A letter is unique if its first and its last position are the same.',
            approach=r"""
**Library search.** For each index, ask for the first and the last occurrence of its letter. No counters are needed, but each question may read the whole string.

* Time: **O(n²)** — up to `n` steps per letter.
* Space: **O(1)**
""",
            code=r"""
class FirstUniqueCharacter {
public:
    int firstUniqChar(const std::string& s) {
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (static_cast<int>(s.find(c)) == static_cast<int>(s.rfind(c))) return i;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  A.step('Ask for the first and last position of each letter.', A.chars('s', s)); for (let i = 0; i < s.length; i++) { const f = s.indexOf(s[i]), l = s.lastIndexOf(s[i]), o = f === l; A.step(`${s[i]}: first ${f}, last ${l}${o ? '. It is unique' : ''}.`, A.chars('s', s, { hl: { [f]: o ? 'ok' : 'bad', [l]: o ? 'ok' : 'bad' } })); if (o) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('No letter is unique.', A.text('Result', -1, 'bad'));
}
A.scenario('Found after some letters', 'loveleetcode', () => run('loveleetcode'));
A.scenario('No unique letter', 'aabb', () => run('aabb'));
""",
        ),
        dict(
            name='Counting array',
            idea='Count every letter, then return the first index whose letter has count 1.',
            approach=r"""
**Two passes.** Count letters in an `int[26]`, then scan for the first letter with count 1.

* Time: **O(n)** — two passes.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class FirstUniqueCharacter {
public:
    int firstUniqChar(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        for (int i = 0; i < std::ssize(s); ++i) {
            if (count[s[i] - 'a'] == 1) return i;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(s) {
  const cnt = {}; [...s].forEach(c => (cnt[c] = (cnt[c] || 0) + 1));
  A.step('Count every letter.', A.chars('s', s), A.map('counts', cnt));
  for (let i = 0; i < s.length; i++) {
    if (cnt[s[i]] === 1) { A.step(`'${s[i]}' at index ${i} appears once: the first unique character.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.text('Result', i, 'ok')); return; }
    A.step(`'${s[i]}' appears ${cnt[s[i]]} times.`, A.chars('s', s, { hl: { [i]: 'bad' } }));
  }
  A.step('Every character repeats.', A.text('Result', -1, 'bad'));
}
A.scenario('loveleetcode', 's = "loveleetcode"', () => run('loveleetcode'));
""",
        ),
    ],
)
