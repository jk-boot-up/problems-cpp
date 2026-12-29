"""58. Length of Last Word"""

PROBLEM = dict(
    num=58,
    slug='length-of-last-word',
    title='Length of Last Word',
    diff='Easy',
    topic='Array / String',
    spec=r"""
Given a string `s` of words and spaces, return the length of the **last** word. A word is a maximal run of non-space characters.

**Example 1**
```
Input:  s = "Hello World"
Output: 5
```

**Example 2**
```
Input:  s = "   fly me   to   the moon  "
Output: 4
```

**Constraints**
* `1 <= s.length <= 10^4`
* `s` has only English letters and spaces, and at least one word.
""",
    test=r"""
static LengthOfLastWord solution;

TEST(simple) { expectEqual(5, solution.lengthOfLastWord("Hello World")); }

TEST(trailingSpaces) { expectEqual(4, solution.lengthOfLastWord("   fly me   to   the moon  ")); }

TEST(singleWord) { expectEqual(5, solution.lengthOfLastWord("luffy")); }
""",
    versions=[
        dict(
            name='Split into words',
            idea='Let the library separate the words and take the last one.',
            approach=r"""
**Library functions.** Reading words from a `std::istringstream` with `>>` skips all spaces, also those at both ends. The last word read is the answer.

* Time: **O(n)** — the whole text is read, although only the end matters.
* Space: **O(n)** — all words.
""",
            code=r"""
class LengthOfLastWord {
public:
    int lengthOfLastWord(const std::string& s) {
        std::istringstream text(s);
        std::vector<std::string> words;
        for (std::string word; text >> word;) words.push_back(word);
        return std::ssize(words.back());
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const W = s.trim().split(/ +/); A.step('The text may have spaces at the ends.', A.chars('s', s)); A.step('Remove them.', A.chars('trimmed', s.trim())); A.step(`Split into ${W.length} word${W.length > 1 ? 's' : ''}.`, A.arr('words', W)); A.step(`The last word is ${W.at(-1)}.`, A.arr('words', W, { hl: { [W.length - 1]: 'ok' } })); A.step(`Length ${W.at(-1).length}.`, A.text('Result', W.at(-1).length, 'ok'));
}
A.scenario('Spaces at the end', '"fly to the moon  "', () => run('fly to the moon  '));
A.scenario('One word', '"luffy"', () => run('luffy'));
""",
        ),
        dict(
            name='Backward scan',
            idea='Scan from the end: skip trailing spaces, then count letters until the next space.',
            approach=r"""
**Backward scan.** Start at the end, skip spaces, then count characters until a space or the start of the string.

* Time: **O(n)** — at worst we scan the whole string once.
* Space: **O(1)** — an index and a counter.
""",
            code=r"""
class LengthOfLastWord {
public:
    int lengthOfLastWord(const std::string& s) {
        int i = std::ssize(s) - 1;
        while (i >= 0 && s[i] == ' ') {
            --i;
        }
        int length = 0;
        while (i >= 0 && s[i] != ' ') {
            ++length;
            --i;
        }
        return length;
    }
};
""",
            trace=r"""
function run(s) {
  let i = s.length - 1, len = 0;
  const shown = [...s].map(c => (c === ' ' ? '␣' : c));
  A.step('Start at the last character and walk backwards.', A.arr('s', shown, { ptr: [[i, 'i']] }), A.vars({ length: len }));
  while (i >= 0 && s[i] === ' ') { A.step(`Index ${i} is a trailing space, so skip it.`, A.arr('s', shown, { ptr: [[i, 'i']], hl: { [i]: 'dim' } }), A.vars({ length: len })); i--; }
  const hl = [];
  while (i >= 0 && s[i] !== ' ') { len++; hl.push([i, 'ok']); A.step(`'${s[i]}' is a letter of the last word. Length is now ${len}.`, A.arr('s', shown, { ptr: [[i, 'i']], hl: hl.slice() }), A.vars({ length: len })); i--; }
  A.step(i >= 0 ? `Index ${i} is a space, so the last word has ended. Its length is ${len}.` : `We reached the start of the string. The last word has length ${len}.`, A.arr('s', shown, { hl }), A.text('Result', len, 'ok'));
}
A.scenario('Trailing spaces', 's = "fly to the moon  "', () => run('fly to the moon  '));
A.scenario('Simple', 's = "Hello World"', () => run('Hello World'));
""",
        ),
    ],
)
