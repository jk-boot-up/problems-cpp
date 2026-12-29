"""151. Reverse Words in a String"""

PROBLEM = dict(
    num=151,
    slug='reverse-words-in-a-string',
    title='Reverse Words in a String',
    diff='Medium',
    topic='Array / String',
    spec=r"""
Given a string `s`, reverse the order of its **words**. A word is a run of non-space characters. The result must have exactly
one space between words and no leading or trailing spaces, even if `s` has extra spaces.

**Example 1**
```
Input:  s = "the sky is blue"
Output: "blue is sky the"
```

**Example 2**
```
Input:  s = "  hello world  "
Output: "world hello"
```

**Example 3**
```
Input:  s = "a good   example"
Output: "example good a"
```

**Constraints**
* `1 <= s.length <= 10^4`; letters, digits and spaces; at least one word.
""",
    test=r"""
static ReverseWords solution;

TEST(simple) { expectEqual("blue is sky the", solution.reverseWords("the sky is blue")); }

TEST(trimsOuterSpaces) { expectEqual("world hello", solution.reverseWords("  hello world  ")); }

TEST(collapsesInnerSpaces) { expectEqual("example good a", solution.reverseWords("a good   example")); }
""",
    versions=[
        dict(
            name='Split, reverse, join',
            idea='Let a string stream split on runs of spaces, reverse the list, and join with single spaces.',
            approach=r"""
**Library calls.** Reading from a `std::istringstream` with `>>` skips any run of spaces and gives the words; `std::reverse` the list; join it with single spaces.
Short and clear, though it allocates an intermediate array.

* Time: **O(n)** — splitting, reversing and joining are linear.
* Space: **O(n)** — the array of words.
""",
            code=r"""
class ReverseWords {
public:
    std::string reverseWords(const std::string& s) {
        std::istringstream in(s);  // >> skips any run of spaces
        std::vector<std::string> words;
        for (std::string word; in >> word;) words.push_back(word);
        std::reverse(words.begin(), words.end());
        return join(words, " ");
    }
};
""",
            trace=r"""
function run(s) {
  const words = s.trim().split(/\s+/);
  A.step('Trim the ends and split on runs of spaces.', A.chars('s', [...s].map(c => (c === ' ' ? '␣' : c)).join('')), A.arr('words', words, { hl: words.map((_, i) => [i, 'sel']) }));
  const r = words.slice().reverse();
  A.step('Reverse the list of words.', A.arr('reversed', r, { hl: r.map((_, i) => [i, 'alt']) }));
  A.step(`Join with single spaces: "${r.join(' ')}".`, A.text('Result', `"${r.join(' ')}"`, 'ok'));
}
A.scenario('Extra spaces', 's = "  hello  world "', () => run('  hello  world '));
""",
        ),
        dict(
            name='Manual right-to-left scan',
            idea='Scan from the right, cut out each word, and append it; spaces collapse naturally.',
            approach=r"""
**Right-to-left scan.** Walk `i` from the end. Skip spaces; mark `end`; move `i` left while it points at a non-space;
the word is `s[i+1 .. end]`. Append it to a `std::string`, with a space before every word but the first.

* Time: **O(n)** — every character is visited once and copied once.
* Space: **O(n)** — the output builder.
""",
            code=r"""
class ReverseWords {
public:
    std::string reverseWords(const std::string& s) {
        std::string sb;
        int i = std::ssize(s) - 1;
        while (i >= 0) {
            while (i >= 0 && s[i] == ' ') {
                --i;
            }
            if (i < 0) {
                break;
            }
            int end = i;
            while (i >= 0 && s[i] != ' ') {
                --i;
            }
            if (!sb.empty()) {
                sb += ' ';
            }
            sb.append(s, i + 1, end - i);
        }
        return sb;
    }
};
""",
            trace=r"""
function run(s) {
  const shown = [...s].map(c => (c === ' ' ? '␣' : c));
  let i = s.length - 1, out = [];
  A.step('Scan from the right. Each time we find a word, cut it out and append it to the result.', A.arr('s', shown, { ptr: [[i, 'i']] }), A.arr('result words', out));
  while (i >= 0) {
    while (i >= 0 && s[i] === ' ') i--;
    if (i < 0) break;
    const end = i;
    while (i >= 0 && s[i] !== ' ') i--;
    out.push(s.slice(i + 1, end + 1));
    const hl = []; for (let t = i + 1; t <= end; t++) hl.push([t, 'ok']);
    A.step(`Found the word "${out[out.length - 1]}" at indices ${i + 1} to ${end}. Append it.`, A.arr('s', shown, { hl, ptr: [[Math.max(i, 0), 'i']] }), A.arr('result words', out, { hl: { [out.length - 1]: 'ok' } }));
  }
  A.step(`Join the words with single spaces: "${out.join(' ')}".`, A.arr('result words', out), A.text('Result', `"${out.join(' ')}"`, 'ok'));
}
A.scenario('Plain sentence', 's = "the sky is blue"', () => run('the sky is blue'));
A.scenario('Edge: extra spaces', 's = "  hello  world "', () => run('  hello  world '));
""",
        ),
    ],
)
