"""819. Most Common Word"""

PROBLEM = dict(
    num=819,
    slug='most-common-word',
    title='Most Common Word',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Return the most frequent word of `paragraph` that is not in `banned`, in lower case. Upper and lower case do not matter, and punctuation separates words. The answer is unique.

**Example**
```
"Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"] → "ball"
"a.", banned = []                                                           → "a"
```

**Constraints**
* `1 <= paragraph.length <= 1000`; symbols are `!?',;.` and space
""",
    test=r"""
static MostCommonWord solution;

TEST(examples) {
    expectEqual("ball", solution.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", {"hit"}));
    expectEqual("a", solution.mostCommonWord("a.", {}));
    expectEqual("b", solution.mostCommonWord("a, a, a, a, b,b,b,c, c", {"a"}));
}
""",
    versions=[
        dict(
            name='Compare all words',
            idea='Split the text and count each word with a loop over all words.',
            approach=r"""
**No map.** For every word that is not banned, count equal words in the list and keep the best.

* Time: **O(w² · l)** — `w` words of length `l`, all pairs compared.
* Space: **O(n)** — the list of words.
""",
            code=r"""
class MostCommonWord {
public:
    std::string mostCommonWord(const std::string& paragraph, const std::vector<std::string>& banned) {
        std::vector<std::string> words(1);
        for (char c : paragraph) {
            if (std::isalpha(c)) words.back() += static_cast<char>(std::tolower(c));
            else if (!words.back().empty()) words.emplace_back();
        }
        std::string best;
        int most = 0;
        for (const std::string& w : words) {
            if (w.empty() || std::find(banned.begin(), banned.end(), w) != banned.end()) continue;
            int count = static_cast<int>(std::count(words.begin(), words.end(), w));
            if (count > most) {
                most = count;
                best = w;
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(p, ban) {
  const W = p.toLowerCase().split(/[^a-z]+/).filter(Boolean); let b = '', m = 0; A.step('Split the text into words.', A.arr('words', W, { noIdx: true })); W.forEach((w, i) => { if (ban.includes(w)) { A.step(`"${w}" is banned.`, A.arr('words', W, { noIdx: true, hl: { [i]: 'bad' } })); return; } const n = W.filter(x => x === w).length; if (n > m) { m = n; b = w; } A.step(`"${w}" occurs ${n} time${n > 1 ? 's' : ''}.`, A.arr('words', W, { noIdx: true, hl: Object.fromEntries(W.map((x, j) => [j, x === w ? 'ok' : ''])) }), A.vars({ best: b, count: m })); }); A.step(`Most common: "${b}".`, A.text('Result', b, 'ok'));
}
A.scenario('One banned word', 'banned: hit', () => run('Bob hit a ball, the hit BALL flew.', ['hit']));
""",
        ),
        dict(
            name='Count while reading',
            idea='Read letter by letter; at the end of each word, count it unless it is banned.',
            approach=r"""
**One pass.** Collect lower-case letters in a buffer. Any other character (or the end) finishes a word: look it up in the set of banned words, count it in a hash map and compare with the best count so far.

* Time: **O(n + b)** — text length plus the length of the banned words.
* Space: **O(n + b)** — map and set.
""",
            code=r"""
class MostCommonWord {
public:
    std::string mostCommonWord(const std::string& paragraph, const std::vector<std::string>& banned) {
        MyHashSet<std::string> skip;
        for (const std::string& b : banned) skip.insert(b);
        MyHashMap<std::string, int> count;
        std::string word;
        std::string best = "";
        for (char c : paragraph + ".") {
            if (std::isalpha(c)) {
                word += static_cast<char>(std::tolower(c));
                continue;
            }
            std::string w = word;
            word.clear();
            if (w.empty() || skip.contains(w)) continue;
            if ((++count[w]) > count.getOrDefault(best, 0)) best = w;
        }
        return best;
    }
};
""",
            trace=r"""
function run(p, ban) {
  const W = p.toLowerCase().split(/[^a-z]+/).filter(Boolean), c = {}; let b = ''; A.step('Split the text into lower-case words.', A.arr('words', W, { noIdx: true }), A.arr('banned', ban, { noIdx: true })); W.forEach((w, i) => { const x = ban.includes(w); if (!x) { c[w] = (c[w] || 0) + 1; if (c[w] > (c[b] || 0)) b = w; } A.step(x ? `"${w}" is banned: skip it.` : `"${w}" seen ${c[w]} time${c[w] > 1 ? 's' : ''}.`, A.arr('words', W, { noIdx: true, hl: { [i]: x ? 'bad' : 'cur' } }), A.map('count', c, { hl: w }), A.vars({ best: b || '–' })); }); A.step(`Most common: "${b}".`, A.text('Result', b, 'ok'));
}
A.scenario('One banned word', 'banned: hit', () => run('Bob hit a ball, the hit BALL flew.', ['hit']));
A.scenario('Nothing banned', 'no banned words', () => run('To be, or not to be; to see!', []));
""",
        ),
    ],
)
