"""557. Reverse Words in a String III"""

PROBLEM = dict(
    num=557,
    slug='reverse-words-in-a-string-iii',
    title='Reverse Words in a String III',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Reverse the characters of every word in `s` while keeping the word order and the single spaces.

**Example**
```
"Let's take LeetCode contest" → "s'teL ekat edoCteeL tsetnoc"
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`; words are separated by single spaces.
""",
    test=r"""
static ReverseWordsIII solution;

TEST(examples) {
    expectEqual("s'teL ekat edoCteeL tsetnoc", solution.reverseWords("Let's take LeetCode contest"));
    expectEqual("rM gniD", solution.reverseWords("Mr Ding"));
}
""",
    versions=[
        dict(
            name='Split and join',
            idea='Reverse each word as a text of its own and join all of them again.',
            approach=r"""
**Library functions.** `split` separates the words, `std::reverse` turns each one around and `join` puts them together. Many short texts are created on the way.

* Time: **O(n)** — each letter is copied a constant number of times.
* Space: **O(n)** — the words.
""",
            code=r"""
class ReverseWordsIII {
public:
    std::string reverseWords(const std::string& s) {
        std::vector<std::string> words = split(s, ' ');
        for (std::string& word : words) std::reverse(word.begin(), word.end());
        return join(words, " ");
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const W = s.split(' '), O = W.slice(); A.step('Split at the spaces.', A.chars('s', s)); A.step(`${W.length} words.`, A.arr('words', O)); W.forEach((w, i) => { O[i] = [...w].reverse().join(''); A.step(`${w} becomes ${O[i]}.`, A.arr('words', O, { hl: { [i]: 'ok' } })); }); A.step('Join them again.', A.text('Result', O.join(' '), 'ok'));
}
A.scenario('Three words', '"Mr Ding here"', () => run('Mr Ding here'));
A.scenario('Four words', '"take the last bus"', () => run('take the last bus'));
""",
        ),
        dict(
            name='Reverse each word',
            idea="Find each word's boundaries and reverse its characters in place.",
            approach=r"""
**Two pointers per word.** Scan for each word's start and end, and swap characters inward.

* Time: **O(n)** — each character is swapped once.
* Space: **O(n)** — the character array.
""",
            code=r"""
class ReverseWordsIII {
public:
    std::string reverseWords(const std::string& s) {
        std::string a = s;
        for (int start = 0; start < std::ssize(a);) {
            int end = start;
            while (end < std::ssize(a) && a[end] != ' ') ++end;
            for (int l = start, r = end - 1; l < r; ++l, --r) {
                std::swap(a[l], a[r]);
            }
            start = end + 1;
        }
        return a;
    }
};
""",
            trace=r"""
function run(s) {
  const a = [...s];
  for (let st = 0; st < a.length;) { let e = st; while (e < a.length && a[e] !== ' ') e++; const w = a.slice(st, e).join(''); a.splice(st, e - st, ...a.slice(st, e).reverse()); A.step(`Reverse "${w}" in place.`, A.chars('s', a.join('').replace(/ /g, '␣'), { range: [st, e - 1] })); st = e + 1; }
  A.step(`Result: "${a.join('')}".`, A.text('Result', a.join(''), 'ok'));
}
A.scenario('Three words', 's = "Mr Ding here"', () => run('Mr Ding here'));
""",
        ),
    ],
)
