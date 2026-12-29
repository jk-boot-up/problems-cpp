"""290. Word Pattern"""

PROBLEM = dict(
    num=290,
    slug='word-pattern',
    title='Word Pattern',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Given a `pattern` of letters and a string `s` of space-separated words, return `true` if `s` **follows** the pattern: there is a
one-to-one correspondence between pattern letters and words.

**Example 1**
```
Input:  pattern = "abba", s = "dog cat cat dog"
Output: true
```

**Example 2**
```
Input:  pattern = "abba", s = "dog cat cat fish"
Output: false
```

**Example 3**
```
Input:  pattern = "aaaa", s = "dog cat cat dog"
Output: false
```

**Constraints**
* `1 <= pattern.length <= 300`; `1 <= s.length <= 3000`; words are lowercase and separated by single spaces.
""",
    test=r"""
static WordPattern solution;

static void checks(const std::string& pattern, const std::string& s, bool expected) {
    expectEqual(expected, solution.wordPattern(pattern, s));
}

TEST(checksTable) {
    checks("abba", "dog cat cat dog", true);
    checks("abba", "dog cat cat fish", false);
    checks("aaaa", "dog cat cat dog", false);
    checks("abba", "dog dog dog dog", false);
    checks("ab", "dog", false);
}
""",
    versions=[
        dict(
            name='Compare first positions',
            idea='A letter and its word must appear for the first time at the same index.',
            approach=r"""
**Library search.** `std::find` returns the first position. For each index, compare the first position of the letter in the pattern with the first position of the word in the list. If they always agree, letters and words belong together one to one.

* Time: **O(n²)** — a search for each index.
* Space: **O(n)** — the words.
""",
            code=r"""
class WordPattern {
public:
    bool wordPattern(const std::string& pattern, const std::string& s) {
        std::vector<std::string> words = split(s, ' ');
        if (words.size() != pattern.size()) return false;
        for (int i = 0; i < std::ssize(words); ++i) {
            auto letter = std::find(pattern.begin(), pattern.end(), pattern[i]) - pattern.begin();
            auto word = std::find(words.begin(), words.end(), words[i]) - words.begin();
            if (letter != word) return false;
        }
        return true;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(p, s) {
  const W = s.split(' '); A.step('Compare the first positions.', A.chars('pattern', p), A.arr('words', W)); if (W.length !== p.length) { A.step(`${p.length} letters, but ${W.length} word${W.length === 1 ? '' : 's'}.`, A.vars({ letters: p.length, words: W.length })); A.step('Different lengths.', A.text('Result', false, 'bad')); return; } for (let i = 0; i < W.length; i++) { const a = p.indexOf(p[i]), b = W.indexOf(W[i]), o = a === b; A.step(`Index ${i}: ${p[i]} first at ${a}, ${W[i]} first at ${b}${o ? '' : ': no match'}.`, A.chars('pattern', p, { hl: { [a]: 'sel', [i]: o ? 'ok' : 'bad' } }), A.arr('words', W, { hl: { [b]: 'sel', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('It does not follow the pattern.', A.text('Result', false, 'bad')); return; } } A.step('It follows the pattern.', A.text('Result', true, 'ok'));
}
A.scenario('Follows the pattern', 'abba', () => run('abba', 'dog cat cat dog'));
A.scenario('One word for two letters', 'abba', () => run('abba', 'dog dog dog dog'));
""",
        ),
        dict(
            name='Two-way mapping',
            idea='Each pattern letter must map to exactly one word and each word to exactly one letter.',
            approach=r"""
**Bijection check.** Split `s` into words; if the counts differ, return `false`. Walk both together with two maps
(letter → word and word → letter); any conflict means the pattern is not followed.

* Time: **O(n)** — n is the length of s; each word is hashed once.
* Space: **O(n)** — the maps hold the distinct words.
""",
            code=r"""
class WordPattern {
public:
    bool wordPattern(const std::string& pattern, const std::string& s) {
        std::vector<std::string> words = split(s, ' ');
        if (words.size() != pattern.size()) return false;
        MyHashMap<char, std::string> letterToWord;
        MyHashMap<std::string, char> wordToLetter;
        for (int i = 0; i < std::ssize(words); ++i) {
            char c = pattern[i];
            const std::string& w = words[i];
            letterToWord.putIfAbsent(c, w);
            wordToLetter.putIfAbsent(w, c);
            if (letterToWord.at(c) != w || wordToLetter.at(w) != c) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(p, s) {
  const w = s.split(' '), pw = new Map(), wp = new Map();
  A.step(`Split s into ${w.length} words and pair them with the ${p.length} pattern letters.`, A.chars('pattern', p), A.arr('words', w));
  if (w.length !== p.length) { A.step('The counts differ, so the pattern cannot match.', A.text('Result', 'false', 'bad')); return; }
  for (let i = 0; i < w.length; i++) {
    const c = p[i];
    if ((pw.has(c) && pw.get(c) !== w[i]) || (wp.has(w[i]) && wp.get(w[i]) !== c)) {
      A.step(pw.has(c) && pw.get(c) !== w[i] ? `'${c}' already means "${pw.get(c)}", not "${w[i]}". The pattern is not followed.` : `"${w[i]}" already belongs to '${wp.get(w[i])}', so '${c}' cannot use it. The pattern is not followed.`, A.chars('pattern', p, { hl: { [i]: 'bad' } }), A.arr('words', w, { hl: { [i]: 'bad' } }), A.hashTable('letter → word', pw), A.hashTable('word → letter', wp), A.text('Result', 'false', 'bad'));
      return;
    }
    pw.set(c, w[i]); wp.set(w[i], c);
    A.step(`'${c}' ↔ "${w[i]}" is consistent.`, A.chars('pattern', p, { hl: { [i]: 'ok' } }), A.arr('words', w, { hl: { [i]: 'ok' } }), A.hashTable('letter → word', pw), A.hashTable('word → letter', wp));
  }
  A.step('Every pair was consistent in both directions, so the answer is true.', A.text('Result', 'true', 'ok'));
}
A.scenario('Follows the pattern', 'pattern = "abba", s = "dog cat cat dog"', () => run('abba', 'dog cat cat dog'));
A.scenario('Word reused for two letters', 'pattern = "abba", s = "dog dog dog dog"', () => run('abba', 'dog dog dog dog'));
""",
        ),
    ],
)
