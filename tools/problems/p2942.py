"""2942. Find Words Containing Character"""

PROBLEM = dict(
    num=2942,
    slug='find-words-containing-character',
    title='Find Words Containing Character',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return the indices of all words that contain the letter `x`, in any order.

**Example**
```
["leet","code"], "e"            → [0,1]
["abc","bcd","aaaa","cbc"], "a" → [0,2]
["abc","bcd","aaaa","cbc"], "z" → []
```

**Constraints**
* up to `50` words with up to `50` letters
""",
    test=r"""
static WordsContaining solution;

TEST(examples) {
    expectEqual({0, 1}, solution.findWordsContaining({"leet", "code"}, 'e'));
    expectEqual({0, 2}, solution.findWordsContaining({"abc", "bcd", "aaaa", "cbc"}, 'a'));
    expectEqual({}, solution.findWordsContaining({"abc", "bcd", "aaaa", "cbc"}, 'z'));
}
""",
    versions=[
        dict(
            name='A set of letters per word',
            idea='Turn each word into a number with one bit per letter, then test a single bit.',
            approach=r"""
**Bitmask.** Bit 0 stands for `a`, bit 25 for `z`. Once the masks exist, each further question about another letter would take only one operation per word.

* Time: **O(L)** — every letter is read once.
* Space: **O(1)** — one number per word at a time.
""",
            code=r"""
class WordsContaining {
public:
    std::vector<int> findWordsContaining(const std::vector<std::string>& words, char x) {
        std::vector<int> found;
        for (int i = 0; i < std::ssize(words); ++i) {
            int letters = 0;
            for (char c : words[i]) letters |= 1 << (c - 'a');
            if (((letters >> (x - 'a')) & 1) == 1) found.push_back(i);
        }
        return found;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(W, x) {
  const F = []; A.step(`Collect the letters of each word, then ask for ${x}.`, A.arr('words', W)); W.forEach((w, i) => { const S = [...new Set(w)].sort(), h = S.includes(x), m = S.reduce((t, c) => t | (1 << (c.charCodeAt(0) - 97)), 0); if (h) F.push(i); A.step(`"${w}" has the letters ${S.join(', ')}: ${h ? `the bit for ${x} is set` : `the bit for ${x} is not set`}.`, A.arr('words', W, { hl: { [i]: h ? 'ok' : 'bad' } }), A.arr('letters', S, { noIdx: true, hl: { [S.indexOf(x)]: 'ok' } }), A.vars({ mask: m.toString(2) }), A.arr('found', F, { noIdx: true })); }); A.step(`${F.length} word${F.length === 1 ? '' : 's'}.`, A.arr('Result', F, { noIdx: true }));
}
A.scenario('Two of four', 'x = "a"', () => run(['abc', 'bcd', 'aaaa', 'cbc'], 'a'));
A.scenario('No hit', 'x = "z"', () => run(['abc', 'bcd', 'xy'], 'z'));
""",
        ),
        dict(
            name='Search each word',
            idea='Collect the indices of the words in which the letter is found.',
            approach=r"""
**indexOf.** It returns the first position or -1, and stops at the first hit.

* Time: **O(L)** — `L` is the number of all letters.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class WordsContaining {
public:
    std::vector<int> findWordsContaining(const std::vector<std::string>& words, char x) {
        std::vector<int> found;
        for (int i = 0; i < std::ssize(words); ++i)
            if (static_cast<int>(words[i].find(x)) >= 0) found.push_back(i);
        return found;
    }
};
""",
            trace=r"""
function run(W, x) {
  const F = []; A.step(`Search ${x} in each word.`, A.arr('words', W)); W.forEach((w, i) => { const k = w.indexOf(x); if (k >= 0) F.push(i); A.step(k < 0 ? `"${w}" does not contain ${x}.` : `"${w}" has ${x} at index ${k}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.chars('word', w, { hl: k < 0 ? {} : { [k]: 'ok' } }), A.arr('found', F, { noIdx: true })); }); A.step(`${F.length} word${F.length === 1 ? '' : 's'}.`, A.arr('Result', F, { noIdx: true }));
}
A.scenario('Two of four', 'x = "a"', () => run(['abc', 'bcd', 'aaaa', 'cbc'], 'a'));
A.scenario('No hit', 'x = "z"', () => run(['abc', 'bcd', 'xy'], 'z'));
""",
        ),
    ],
)
