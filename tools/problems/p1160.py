"""1160. Find Words That Can Be Formed by Characters"""

PROBLEM = dict(
    num=1160,
    slug='find-words-that-can-be-formed-by-characters',
    title='Find Words That Can Be Formed by Characters',
    diff='Easy',
    topic='Counting',
    spec=r"""
A word is good if it can be written with the letters of `chars`, using each at most once per word. Return the sum of the lengths of all good words.

**Example**
```
["cat","bt","hat","tree"], "atach"                → 6
["hello","world","leetcode"], "welldonehoneyr"    → 10
```

**Constraints**
* up to `1000` words with up to `100` letters
""",
    test=r"""
static WordsFromCharacters solution;

TEST(examples) {
    expectEqual(6, solution.countCharacters({"cat", "bt", "hat", "tree"}, "atach"));
    expectEqual(10, solution.countCharacters({"hello", "world", "leetcode"}, "welldonehoneyr"));
    expectEqual(0, solution.countCharacters({"aa"}, "a"));
}
""",
    versions=[
        dict(
            name='Cross out letters',
            idea='Take the letters of each word out of a copy of chars, one after the other.',
            approach=r"""
**Direct simulation.** For each letter, search it in the remaining supply and delete it. If it is not found, the word is not good.

* Time: **O(n · m)** — a search in `chars` (length `m`) for each of `n` letters.
* Space: **O(m)** — the copy.
""",
            code=r"""
class WordsFromCharacters {
public:
    int countCharacters(const std::vector<std::string>& words, const std::string& chars) {
        int total = 0;
        for (const std::string& word : words) {
            std::string left = chars;
            bool good = true;
            for (int i = 0; i < std::ssize(word) && good; ++i) {
                int at = static_cast<int>(left.find(word.substr(i, 1)));
                if (at < 0) good = false;
                else left.erase(at, 1);
            }
            if (good) total += std::ssize(word);
        }
        return total;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(W, ch) {
  let t = 0; A.step('Cross out the letters of each word.', A.chars('chars', ch)); W.forEach(w => { const u = {}; let bad = ''; for (const c of w) { let k = -1; for (let i = 0; i < ch.length; i++) if (ch[i] === c && !u[i]) { k = i; break; } if (k < 0) { bad = c; break; } u[k] = 'ok'; } if (!bad) t += w.length; A.step(bad ? `"${w}": no ${bad} is left.` : `"${w}" is good: add ${w.length}.`, A.chars('chars', ch, { hl: u }), A.vars({ total: t })); }); A.step(`Total length: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two good words', '"atach"', () => run(['cat', 'bt', 'hat', 'tree'], 'atach'));
""",
        ),
        dict(
            name='Compare letter counts',
            idea='A word is good if no letter occurs more often in it than in chars.',
            approach=r"""
**Counting.** Count the letters of `chars` once. For each word, count its letters and stop as soon as one count is larger than the supply.

* Time: **O(n)** — `n` is the total number of letters.
* Space: **O(1)** — 26 counters each.
""",
            code=r"""
class WordsFromCharacters {
public:
    int countCharacters(const std::vector<std::string>& words, const std::string& chars) {
        std::vector<int> supply(26);
        for (char c : chars) ++supply[c - 'a'];
        int total = 0;
        for (const std::string& word : words) {
            std::vector<int> used(26);
            bool good = true;
            for (char c : word) good &= ++used[c - 'a'] <= supply[c - 'a'];
            if (good) total += std::ssize(word);
        }
        return total;
    }
};
""",
            trace=r"""
function run(W, ch) {
  const N = s => [...s].reduce((o, c) => ((o[c] = (o[c] || 0) + 1), o), {}), S = N(ch); let t = 0; A.step('Count the letters in the supply.', A.chars('chars', ch), A.map('supply', S)); W.forEach((w, i) => { const u = N(w), m = Object.keys(u).filter(c => u[c] > (S[c] || 0)); if (!m.length) t += w.length; A.step(m.length ? `"${w}": not enough ${m.join(', ')}.` : `"${w}" is good: add ${w.length}.`, A.arr('words', W, { noIdx: true, hl: { [i]: m.length ? 'bad' : 'ok' } }), A.map('needed', u), A.map('supply', S), A.vars({ total: t })); }); A.step(`Total length: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two good words', '"atach"', () => run(['cat', 'bt', 'hat', 'tree'], 'atach'));
A.scenario('Longer words', '"welldonehoneyr"', () => run(['hello', 'world', 'leetcode'], 'welldonehoneyr'));
""",
        ),
    ],
)
