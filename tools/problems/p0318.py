"""318. Maximum Product of Word Lengths"""

PROBLEM = dict(
    num=318,
    slug='maximum-product-of-word-lengths',
    title='Maximum Product of Word Lengths',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return the maximum value of `length(a) * length(b)` over two words of `words` that share **no** letters. Return 0 if no such pair exists.

**Example**
```
["abcw","baz","foo","bar","xtfn","abcdef"] → 16   ("abcw", "xtfn")
["a","ab","abc","d","cd","bcd","abcd"]     → 4    ("ab", "cd")
["a","aa","aaa","aaaa"]                    → 0
```

**Constraints**
* `2 <= words.length <= 1000`, lower-case words of length at most 1000
""",
    test=r"""
static MaxProductWordLengths solution;

TEST(examples) {
    expectEqual(16, solution.maxProduct({"abcw", "baz", "foo", "bar", "xtfn", "abcdef"}));
    expectEqual(4, solution.maxProduct({"a", "ab", "abc", "d", "cd", "bcd", "abcd"}));
    expectEqual(0, solution.maxProduct({"a", "aa", "aaa", "aaaa"}));
}
""",
    versions=[
        dict(
            name='Compare the letters directly',
            idea='Search for a common letter in every pair of words.',
            approach=r"""
**Brute force.** Pairs whose product cannot beat the best one are skipped. For the others, each letter of one word is searched in the other one.

* Time: **O(L²)** — for words with `L` letters in total.
* Space: **O(1)**
""",
            code=r"""
class MaxProductWordLengths {
public:
    int maxProduct(const std::vector<std::string>& words) {
        int best = 0;
        for (int i = 0; i < std::ssize(words); ++i) {
            for (int j = i + 1; j < std::ssize(words); ++j) {
                int product = std::ssize(words[i]) * std::ssize(words[j]);
                if (product > best && !common(words[i], words[j])) best = product;
            }
        }
        return best;
    }

private:
    bool common(const std::string& a, const std::string& b) {
        for (char c : a)
            if (static_cast<int>(b.find(c)) >= 0) return true;
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(W) {
  let b = 0; A.step('Test all pairs of words.', A.arr('words', W)); for (let i = 0; i < W.length; i++) for (let j = i + 1; j < W.length; j++) { const p = W[i].length * W[j].length, c = [...W[i]].find(x => W[j].includes(x)), s = p <= b, o = !s && !c; if (o) b = p; A.step(`${W[i]} and ${W[j]}: ${s ? `the product ${p} is not larger than ${b}, skip` : c ? `both contain ${c}` : `no common letter, ${p} is the new maximum`}.`, A.arr('words', W, { hl: { [i]: o ? 'ok' : s ? 'sel' : 'bad', [j]: o ? 'ok' : s ? 'sel' : 'bad' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Six words', 'abcw, baz, foo, bar, xtfn, abcdef', () => run(['abcw', 'baz', 'foo', 'bar', 'xtfn', 'abcdef']));
A.scenario('Always a common letter', 'a, aa, aaa', () => run(['a', 'aa', 'aaa']));
""",
        ),
        dict(
            name='Letter bitmasks',
            idea="A 26-bit mask per word turns 'no common letters' into a single AND.",
            approach=r"""
**Masks.** Bit `c` of `mask[i]` is set when word `i` contains letter `c`. Two words share no letter exactly when `mask[i] & mask[j] == 0`.
Compare every pair in O(1).

* Time: **O(L + n²)** — `L` letters to build the masks, then all pairs.
* Space: **O(n)** — one mask per word.
""",
            code=r"""
class MaxProductWordLengths {
public:
    int maxProduct(const std::vector<std::string>& words) {
        int n = std::ssize(words);
        std::vector<int> mask(n);
        for (int i = 0; i < n; ++i)
            for (char c : words[i]) mask[i] |= 1 << (c - 'a');
        int best = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if ((mask[i] & mask[j]) == 0)
                    best = std::max(best, static_cast<int>(words[i].size()) * static_cast<int>(words[j].size()));
        return best;
    }
};
""",
            trace=r"""
function run(words) {
  const mask = words.map(w => [...w].reduce((m, c) => m | (1 << (c.charCodeAt(0) - 97)), 0));
  const bits = m => [...'abcdefghijklmnopqrstuvwxyz'].filter((_, i) => m & (1 << i)).join('');
  A.step('Turn each word into a set of letters stored as bits.', A.arr('words', words), A.arr('letters in mask', mask.map(bits)));
  let best = 0, pair = null;
  for (let i = 0; i < words.length; i++) for (let j = i + 1; j < words.length; j++) {
    if (mask[i] & mask[j]) continue;
    const p = words[i].length * words[j].length, better = p > best;
    if (better) { best = p; pair = [i, j]; }
    A.step(`"${words[i]}" & "${words[j]}" = 0: no shared letter. Product ${words[i].length} × ${words[j].length} = ${p}${better ? ', the best so far' : ''}.`, A.arr('words', words, { hl: { [i]: better ? 'ok' : 'cur', [j]: better ? 'ok' : 'cur' } }), A.vars({ best }));
  }
  A.step(pair ? `Best pair: "${words[pair[0]]}" and "${words[pair[1]]}", product ${best}.` : 'Every pair shares a letter.', A.text('Result', best, best ? 'ok' : 'bad'));
}
A.scenario('Classic', '["abcw","baz","foo","bar","xtfn","abcdef"]', () => run(['abcw', 'baz', 'foo', 'bar', 'xtfn', 'abcdef']));
A.scenario('Small words', '["a","ab","abc","d","cd","bcd"]', () => run(['a', 'ab', 'abc', 'd', 'cd', 'bcd']));
""",
        ),
    ],
)
