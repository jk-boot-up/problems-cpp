"""1768. Merge Strings Alternately"""

PROBLEM = dict(
    num=1768,
    slug='merge-strings-alternately',
    title='Merge Strings Alternately',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Merge `word1` and `word2` by alternating their letters, starting with `word1`. If one is longer, append its remaining letters.

**Example**
```
"abc", "pqr"  → "apbqcr"
"ab", "pqrs"  → "apbqrs"
```

**Constraints**
* `1 <= word1.length, word2.length <= 100`
""",
    test=r"""
static MergeStringsAlternately solution;

static void merges(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.mergeAlternately(a, b));
}

TEST(mergesTable) {
    merges("abc", "pqr", "apbqcr");
    merges("ab", "pqrs", "apbqrs");
    merges("abcd", "pq", "apbqcd");
}
""",
    versions=[
        dict(
            name='Alternating pointers',
            idea='Take one letter from each string in turn; append whatever is left of the longer one.',
            approach=r"""
**One loop.** For `i` from 0 to the longer length, append `word1[i]` and `word2[i]` when they exist.

* Time: **O(m + n)** — each letter once.
* Space: **O(m + n)** — the result.
""",
            code=r"""
class MergeStringsAlternately {
public:
    std::string mergeAlternately(const std::string& word1, const std::string& word2) {
        std::string sb;
        for (int i = 0; i < std::max(static_cast<int>(word1.size()), static_cast<int>(word2.size())); ++i) {
            if (i < std::ssize(word1)) sb += word1[i];
            if (i < std::ssize(word2)) sb += word2[i];
        }
        return sb;
    }
};
""",
            trace=r"""
function run(a, b) {
  let out = '';
  for (let i = 0; i < Math.max(a.length, b.length); i++) {
    if (i < a.length) out += a[i];
    if (i < b.length) out += b[i];
    A.step(`Position ${i}: take ${i < a.length ? `'${a[i]}'` : 'nothing'} from word1 and ${i < b.length ? `'${b[i]}'` : 'nothing'} from word2.`, A.chars('word1', a, { hl: { [i]: 'sel' } }), A.chars('word2', b, { hl: { [i]: 'alt' } }), A.chars('merged', out, { hl: { [out.length - 1]: 'ok' } }));
  }
  A.step(`Result: "${out}".`, A.text('Result', out, 'ok'));
}
A.scenario('Different lengths', 'word1 = "ab", word2 = "pqrs"', () => run('ab', 'pqrs'));
""",
        ),
        dict(
            name='One index for both',
            idea='Take from each word as long as the index is inside.',
            approach=r"""
**Common index.** Run up to the longer length. In each round, both words contribute their letter if they still have one. No separate loops for the rest are needed.

* Time: **O(m + n)** — each letter is appended once.
* Space: **O(m + n)** — the result.
""",
            code=r"""
class MergeStringsAlternately {
public:
    std::string mergeAlternately(const std::string& word1, const std::string& word2) {
        std::string out;
        for (int i = 0; i < std::max(static_cast<int>(word1.size()), static_cast<int>(word2.size())); ++i) {
            if (i < std::ssize(word1)) out += word1[i];
            if (i < std::ssize(word2)) out += word2[i];
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, b) {
  let o = ''; A.step('One index runs over both words.', A.chars('word1', a), A.chars('word2', b)); for (let i = 0; i < Math.max(a.length, b.length); i++) { const x = a[i] || '', y = b[i] || ''; o += x + y; A.step(`Index ${i}: ${x && y ? `append ${x} and ${y}` : `only ${x || y} is there`}.`, A.chars('word1', a, { hl: x ? { [i]: 'cur' } : {} }), A.chars('word2', b, { hl: y ? { [i]: 'cur' } : {} }), A.chars('merged', o)); } A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Second word is longer', '"ab" and "pqrs"', () => run('ab', 'pqrs'));
A.scenario('Equal lengths', '"abc" and "pqr"', () => run('abc', 'pqr'));
""",
        ),
    ],
)
