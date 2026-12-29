"""139. Word Break"""

PROBLEM = dict(
    num=139,
    slug='word-break',
    title='Word Break',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return `true` if `s` can be split into a sequence of one or more words from `wordDict` (words may be reused).

**Example**
```
s = "leetcode", wordDict = ["leet","code"]            → true
s = "applepenapple", wordDict = ["apple","pen"]       → true
s = "catsandog", wordDict = ["cats","dog","sand","and","cat"] → false
```

**Constraints**
* `1 <= s.length <= 300`; `1 <= wordDict.length <= 1000`; `1 <= wordDict[i].length <= 20`
""",
    test=r"""
static WordBreak solution;

TEST(examples) {
    expectTrue(solution.wordBreak("leetcode", {"leet", "code"}));
    expectTrue(solution.wordBreak("applepenapple", {"apple", "pen"}));
    expectFalse(solution.wordBreak("catsandog", {"cats", "dog", "sand", "and", "cat"}));
}

TEST(longRepeated) { expectFalse(solution.wordBreak(std::string(150, 'a') + "b", {"a", "aa", "aaa", "aaaa"})); }
""",
    versions=[
        dict(
            name='Search over positions',
            idea='Each position is a node, and each fitting word leads to a later position.',
            approach=r"""
**Breadth-first search.** Begin at position 0. From each position, try every word of the dictionary; if it fits, its end is the next position. Marks make sure that each position is handled once. The word can be split if the end is reached.

* Time: **O(n · W)** — `W` is the total length of all words in the dictionary.
* Space: **O(n)** — queue and marks.
""",
            code=r"""
class WordBreak {
public:
    bool wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        std::vector<bool> seen(s.size() + 1);
        std::queue<int> queue;
        queue.push(0);
        while (!queue.empty()) {
            int from = queue.front();
            queue.pop();
            for (const std::string& word : wordDict) {
                int to = from + std::ssize(word);
                if (!(s.compare(from, word.size(), word) == 0) || seen[to]) continue;
                if (to == std::ssize(s)) return true;
                seen[to] = true;
                queue.push(to);
            }
        }
        return false;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, D) {
  const S = new Set(), q = [0]; A.step('Begin at position 0.', A.chars('s', s, { hl: { 0: 'cur' } }), A.arr('words', D, { noIdx: true }), A.arr('queue', q, { noIdx: true })); while (q.length) { const f = q.shift(), F = D.filter(w => s.startsWith(w, f)), N = F.map(w => f + w.length).filter(t => !S.has(t)); N.forEach(t => { S.add(t); q.push(t); }); A.step(F.length ? `At ${f}: ${F.join(' and ')} fit${F.length === 1 ? 's' : ''}${N.length ? `, continue at ${N.join(' and ')}` : ', but the end is already known'}.` : `At ${f}: no word fits.`, A.chars('s', s, { hl: { [f]: F.length ? 'cur' : 'bad', ...Object.fromEntries(N.map(t => [t, 'ok'])) } }), A.arr('words', D, { noIdx: true, hl: Object.fromEntries(F.map(w => [D.indexOf(w), 'ok'])) }), A.arr('queue', q, { noIdx: true })); if (S.has(s.length)) { A.step('The end is reached.', A.text('Result', true, 'ok')); return; } } A.step('No position is left.', A.vars({ reached: [...S].join(', ') || 'nothing' })); A.step('It cannot be split.', A.text('Result', false, 'bad'));
}
A.scenario('Splits', 'applepenapple', () => run('applepenapple', ['apple', 'pen']));
A.scenario('No split', 'catsandog', () => run('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']));
""",
        ),
        dict(
            name='DP over prefixes',
            idea='ok[i] is true when the first i characters split into words: some earlier ok[j] plus a dictionary word s[j..i).',
            approach=r"""
**Prefix DP.** `ok[0] = true`. For each end `i`, look back at most `maxLen` characters: `ok[i]` is true if some `ok[j]` is true and
`s.substr(j, i - j)` is in the dictionary (a `MyHashSet`).

* Time: **O(n · L²)** — n ends × up to L starts × O(L) substring hashing (L = longest word).
* Space: **O(n + D)** — the dp array and the dictionary set.
""",
            code=r"""
class WordBreak {
public:
    bool wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        MyHashSet<std::string> words;
        int maxLen = 0;
        for (const std::string& w : wordDict) {
            words.insert(w);
            maxLen = std::max(maxLen, static_cast<int>(w.size()));
        }
        std::vector<bool> ok(s.size() + 1);
        ok[0] = true;
        for (int i = 1; i <= std::ssize(s); ++i) {
            for (int j = i - 1; j >= std::max(0, i - maxLen); --j) {
                if (ok[j] && words.contains(s.substr(j, i - j))) {
                    ok[i] = true;
                    break;
                }
            }
        }
        return ok[std::ssize(s)];
    }
};
""",
            trace=r"""
function run(s, dict) {
  const words = new Set(dict), ok = [true, ...new Array(s.length).fill(false)], from = [];
  A.step('ok[i] means the first i characters can be split into words. ok[0] is true: the empty prefix.', A.chars('s', s), A.arr('ok', ok.map(v => (v ? 'T' : 'F'))), A.hashTable('dictionary', words));
  for (let i = 1; i <= s.length; i++) {
    for (let j = i - 1; j >= 0; j--) if (ok[j] && words.has(s.slice(j, i))) { ok[i] = true; from[i] = j; break; }
    const hl = {}; if (ok[i]) for (let t = from[i]; t < i; t++) hl[t] = 'ok';
    A.step(ok[i] ? `ok[${i}] is true: ok[${from[i]}] holds and "${s.slice(from[i], i)}" is a word.` : `ok[${i}] is false: no word ends here after a valid split.`, A.chars('s', s, { hl, range: [0, i - 1] }), A.arr('ok', ok.map(v => (v ? 'T' : 'F')), { hl: { [i]: ok[i] ? 'ok' : 'bad', ...(ok[i] ? { [from[i]]: 'sel' } : {}) } }));
  }
  A.step(`ok[${s.length}] = ${ok[s.length]}.`, A.text('Result', String(ok[s.length]), ok[s.length] ? 'ok' : 'bad'));
}
A.scenario('Splits', 's = "applepenapple"', () => run('applepenapple', ['apple', 'pen']));
A.scenario('No split', 's = "catsandog"', () => run('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']));
""",
        ),
    ],
)
