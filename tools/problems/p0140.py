"""140. Word Break II"""

PROBLEM = dict(
    num=140,
    slug='word-break-ii',
    title='Word Break II',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Return every way to split `s` into a space-separated sentence of dictionary words (words may be reused), in any order.

**Example**
```
s = "catsanddog", wordDict = ["cat","cats","and","sand","dog"] → ["cats and dog","cat sand dog"]
s = "catsandog", same dict → []
```

**Constraints**
* `1 <= s.length <= 20`
""",
    test=r"""
TEST(examples) {
    expectEqual(std::set<std::string>{"cats and dog", "cat sand dog"},
                asSet(WordBreakII().wordBreak("catsanddog", {"cat", "cats", "and", "sand", "dog"})));
    expectEqual(std::set<std::string>{"pine apple pen apple", "pineapple pen apple", "pine applepen apple"},
                asSet(WordBreakII().wordBreak("pineapplepenapple", {"apple", "pen", "applepen", "pine", "pineapple"})));
    expectEqual({}, WordBreakII().wordBreak("catsandog", {"cats", "dog", "sand", "and", "cat"}));
}
""",
    versions=[
        dict(
            name='Backtracking without memory',
            idea='Choose a fitting word, continue with the rest, and take it back.',
            approach=r"""
**Direct search.** At each position, try all prefixes that are in the dictionary. A sentence is complete at the end of the text. Rests that cannot be split are examined again for each way that leads to them.

* Time: **O(2ⁿ · n)** — up to two choices at every gap.
* Space: **O(n + W)** — recursion depth and the dictionary with `W` letters.
""",
            code=r"""
class WordBreakII {
public:
    std::vector<std::string> wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        MyHashSet<std::string> words;
        for (const std::string& word : wordDict) words.insert(word);
        std::vector<std::string> out;
        std::vector<std::string> sentence;
        split(s, 0, words, sentence, out);
        return out;
    }

private:
    void split(const std::string& s, int from, const MyHashSet<std::string>& words, std::vector<std::string>& sentence,
               std::vector<std::string>& out) {
        if (from == std::ssize(s)) {
            out.push_back(join(sentence, " "));
            return;
        }
        for (int to = from + 1; to <= std::ssize(s); ++to) {
            std::string word = s.substr(from, to - from);
            if (!words.contains(word)) continue;
            sentence.push_back(word);
            split(s, to, words, sentence, out);
            sentence.pop_back();
        }
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s, D) {
  const O = [], P = []; const V = (a, b, c) => [A.chars('s', s, { hl: Object.fromEntries([...Array(b - a).keys()].map(i => [a + i, c])) }), A.arr('sentence', P, { noIdx: true }), A.arr('found', O, { noIdx: true })]; A.step(`Words: ${D.join(', ')}.`, V(0, 0, '')); const f = a => { if (a === s.length) { O.push(P.join(' ')); A.step('The text is used up: a sentence.', V(0, s.length, 'ok')); return; } let any = false; for (let b = a + 1; b <= s.length; b++) { const w = s.slice(a, b); if (!D.includes(w)) continue; any = true; P.push(w); A.step(`At ${a}: take ${w}.`, V(a, b, 'cur')); f(b); P.pop(); } if (!any) A.step(`No word fits at ${a}: go back.`, V(a, s.length, 'bad')); }; f(0); A.step(`${O.length} sentence${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two sentences', 'catsanddog', () => run('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog']));
A.scenario('No sentence', 'catsandog', () => run('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']));
""",
        ),
        dict(
            name='Memoized backtracking',
            idea='Backtrack over dictionary-word prefixes, memoizing all sentences for each suffix.',
            approach=r"""
**Memo on the start index.** `sentences(i)` lists all sentences for `s[i..]`: for each dictionary word that starts at `i`, prepend it to every
sentence of the remainder. Cache results per index in a `MyHashMap`.

* Time: **O(2ⁿ)** — the number of sentences itself can be exponential.
* Space: **O(2ⁿ)** — the memoized sentences.
""",
            code=r"""
class WordBreakII {
    MyHashMap<int, std::vector<std::string>> memo;
    MyHashSet<std::string> dict;

public:
    std::vector<std::string> wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        dict = {};
        for (const std::string& w : wordDict) dict.insert(w);
        return sentences(s, 0);
    }

private:
    std::vector<std::string> sentences(const std::string& s, int i) {
        const std::vector<std::string>* cached = memo.find(i);
        if (cached != nullptr) return *cached;
        std::vector<std::string> out;
        if (i == std::ssize(s)) out.push_back("");
        for (int j = i + 1; j <= std::ssize(s); ++j) {
            std::string word = s.substr(i, j - i);
            if (!dict.contains(word)) continue;
            for (const std::string& rest : sentences(s, j)) out.push_back(rest.empty() ? word : word + " " + rest);
        }
        memo[i] = out;
        return out;
    }
};
""",
            trace=r"""
function run(s, dict) {
  const words = new Set(dict), memo = new Map();
  const sent = i => {
    if (memo.has(i)) return memo.get(i);
    const out = i === s.length ? [''] : [];
    for (let j = i + 1; j <= s.length; j++) { const w = s.slice(i, j); if (!words.has(w)) continue; for (const rest of sent(j)) out.push(rest ? w + ' ' + rest : w); }
    memo.set(i, out);
    A.step(`Suffix "${s.slice(i)}" can be written as: ${out.length ? out.map(x => `"${x}"`).join(', ') : 'nothing'}.`, A.chars('s', s, { range: [i, s.length - 1] }), A.hashTable('memo (start → sentences)', new Map([...memo].map(([k, v]) => [k, v.length]))));
    return out;
  };
  const r = sent(0);
  A.step(`${r.length} sentence${r.length === 1 ? '' : 's'}.`, A.arr('sentences', r));
}
A.scenario('catsanddog', 'dict = [cat, cats, and, sand, dog]', () => run('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog']));
""",
        ),
    ],
)
