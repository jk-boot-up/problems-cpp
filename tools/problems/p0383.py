"""383. Ransom Note"""

PROBLEM = dict(
    num=383,
    slug='ransom-note',
    title='Ransom Note',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Return `true` if `ransomNote` can be built from the letters of `magazine`, using each magazine letter at most once.

**Example 1**
```
Input:  ransomNote = "a", magazine = "b"
Output: false
```

**Example 2**
```
Input:  ransomNote = "aa", magazine = "aab"
Output: true
```

**Constraints**
* `1 <= ransomNote.length, magazine.length <= 10^5`; lowercase letters.
""",
    test=r"""
static RansomNote solution;

static void checks(const std::string& note, const std::string& magazine, bool expected) {
    expectEqual(expected, solution.canConstruct(note, magazine));
}

TEST(checksTable) {
    checks("a", "b", false);
    checks("aa", "ab", false);
    checks("aa", "aab", true);
    checks("abc", "cbaxyz", true);
}
""",
    versions=[
        dict(
            name='Strike out letters',
            idea='Search each needed letter in the magazine and delete it there.',
            approach=r"""
**Direct simulation.** Each letter of the magazine can be used once, so it disappears after use. If a letter is not found, the note is impossible.

* Time: **O(m · n)** — one search with deletion per letter.
* Space: **O(m)** — a changeable copy of the magazine.
""",
            code=r"""
class RansomNote {
public:
    bool canConstruct(const std::string& ransomNote, const std::string& magazine) {
        std::string letters = magazine;
        for (char c : ransomNote) {
            int i = static_cast<int>(letters.find(std::string(1, c)));
            if (i < 0) return false;
            letters.erase(i, 1);
        }
        return true;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(r, m) {
  let L = [...m]; A.step('Search each letter of the note.', A.chars('ransomNote', r), A.chars('magazine', L)); for (let k = 0; k < r.length; k++) { const i = L.indexOf(r[k]); if (i < 0) { A.step(`No ${r[k]} is left.`, A.chars('ransomNote', r, { hl: { [k]: 'bad' } }), A.chars('magazine', L)); A.step('Impossible.', A.text('Result', false, 'bad')); return; } A.step(`${r[k]} found at ${i}: cut it out.`, A.chars('ransomNote', r, { hl: { [k]: 'cur' } }), A.chars('magazine', L, { hl: { [i]: 'ok' } })); L.splice(i, 1); } A.step('All letters were found.', A.chars('left over', L.length ? L : ' ')); A.step('Possible.', A.text('Result', true, 'ok'));
}
A.scenario('Enough letters', '"aab" from "baac"', () => run('aab', 'baac'));
A.scenario('A letter is missing', '"aa" from "ab"', () => run('aa', 'ab'));
""",
        ),
        dict(
            name='Letter counts',
            idea="Count the magazine's letters, then spend one count per letter of the note.",
            approach=r"""
**Counting array.** Count each letter of `magazine` in an `int[26]`. For each letter of the note, decrement its count; if it
goes negative, the magazine lacks that letter.

* Time: **O(m + n)** — one pass over each string.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class RansomNote {
public:
    bool canConstruct(const std::string& ransomNote, const std::string& magazine) {
        std::vector<int> count(26);
        for (char c : magazine) ++count[c - 'a'];
        for (char c : ransomNote) {
            if (--count[c - 'a'] < 0) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(note, mag) {
  const cnt = new Map();
  for (const c of mag) cnt.set(c, (cnt.get(c) || 0) + 1);
  A.step('Count the letters available in the magazine.', A.chars('magazine', mag), A.map('available', cnt));
  for (let i = 0; i < note.length; i++) {
    const c = note[i], left = (cnt.get(c) || 0) - 1;
    cnt.set(c, left);
    if (left < 0) { A.step(`The note needs another '${c}', but the magazine has none left. The answer is false.`, A.chars('ransomNote', note, { hl: { [i]: 'bad' } }), A.map('available', cnt), A.text('Result', 'false', 'bad')); return; }
    A.step(`Use one '${c}'. ${left} left.`, A.chars('ransomNote', note, { hl: [...Array(i + 1).keys()].map(t => [t, t === i ? 'cur' : 'ok']) }), A.map('available', cnt));
  }
  A.step('Every letter of the note was covered, so the answer is true.', A.chars('ransomNote', note, { hl: [...note].map((_, t) => [t, 'ok']) }), A.text('Result', 'true', 'ok'));
}
A.scenario('Enough letters', 'ransomNote = "aab", magazine = "baac"', () => run('aab', 'baac'));
A.scenario('Missing a letter', 'ransomNote = "aa", magazine = "ab"', () => run('aa', 'ab'));
""",
        ),
    ],
)
