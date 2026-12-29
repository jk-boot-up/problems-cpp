"""126. Word Ladder II"""

PROBLEM = dict(
    num=126,
    slug='word-ladder-ii',
    title='Word Ladder II',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
Return **all** shortest transformation sequences from `beginWord` to `endWord`, changing one letter at a time, where every word after the first must be in `wordList`.

**Example**
```
hit → cog, [hot,dot,dog,lot,log,cog] → [[hit,hot,dot,dog,cog],[hit,hot,lot,log,cog]]
hit → cog, [hot,dot,dog,lot,log]     → []
```

**Constraints**
* word length up to `5`, up to `500` distinct words
""",
    test=r"""
static WordLadderII solution;

TEST(examples) {
    expectEqual(
        std::set<std::vector<std::string>>{{"hit", "hot", "dot", "dog", "cog"}, {"hit", "hot", "lot", "log", "cog"}},
        asSet(solution.findLadders("hit", "cog", {"hot", "dot", "dog", "lot", "log", "cog"})));
    expectEqual({}, solution.findLadders("hit", "cog", {"hot", "dot", "dog", "lot", "log"}));
    expectEqual({{"a", "c"}}, solution.findLadders("a", "c", {"a", "b", "c"}));
}
""",
    versions=[
        dict(
            name='BFS over whole paths',
            idea='Keep complete paths in the queue; the first level that reaches the end word holds all answers.',
            approach=r"""
**Queue of paths.** Extend every path of the current level by each unused neighbour. Words are removed only after a level is finished, so several paths may share a
word on the same level. Stop after the level in which `endWord` appears.

* Time: **O(P · N · L)** — `P` partial paths may be exponential in the worst case.
* Space: **O(P · N)** — all partial paths are stored.
""",
            code=r"""
class WordLadderII {
public:
    std::vector<std::vector<std::string>> findLadders(const std::string& beginWord, const std::string& endWord,
                                                      const std::vector<std::string>& wordList) {
        std::vector<std::string> unused = wordList;
        std::erase(unused, beginWord);
        std::vector<std::vector<std::string>> level = {std::vector<std::string>{beginWord}}, ladders;
        while (!level.empty() && ladders.empty()) {
            std::vector<std::vector<std::string>> next;
            MyHashSet<std::string> used;
            for (const std::vector<std::string>& path : level) {
                for (const std::string& w : unused) {
                    if (!oneApart(path.back(), w)) continue;
                    std::vector<std::string> longer = path;
                    longer.push_back(w);
                    used.insert(w);
                    next.push_back(longer);
                    if (w == endWord) ladders.push_back(longer);
                }
            }
            std::erase_if(unused, [&](const std::string& w) { return used.contains(w); });
            level = std::move(next);
        }
        return ladders;
    }

private:
    bool oneApart(const std::string& a, const std::string& b) {
        int diff = 0;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] != b[i]) ++diff;
        }
        return diff == 1;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
const near = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
function run(s, e, list) {
  let un = list.filter(w => w !== s), L = [[s]], ans = []; A.step('Keep whole paths and extend all of them by one word per level.', A.arr('unused words', un, { noIdx: true }), A.grid('paths', L));
  while (L.length && !ans.length) { const nx = []; for (const p of L) for (const w of un) if (near(p.at(-1), w)) nx.push([...p, w]); const used = new Set(nx.map(p => p.at(-1))); un = un.filter(w => !used.has(w)); ans = nx.filter(p => p.at(-1) === e); A.step(nx.length ? `${nx.length} path${nx.length === 1 ? '' : 's'} now. Remove ${[...used].join(', ')} from the unused words.` : 'No path can be extended.', A.arr('unused words', un, { noIdx: true }), A.grid('paths', nx.length ? nx : [['none']])); L = nx; }
  A.step(`${ans.length} shortest sequence${ans.length === 1 ? '' : 's'} to "${e}".`, A.grid('Result', ans.length ? ans : [['none']]));
}
A.scenario('Two ladders', 'hit → cog', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']));
""",
        ),
        dict(
            name='BFS distances, then backtrack',
            idea='BFS records how far each word is from the start; walk back from the end through words exactly one step closer.',
            approach=r"""
**Layers first, paths second.** A BFS from `beginWord` stores the distance of every reachable word. Then a depth-first search starts at `endWord` and only steps to
neighbours whose distance is exactly one less, so every completed path is a shortest one and no dead ends are explored.

* Time: **O(N · L · 26 + P)** — `N` words of length `L`, plus the size `P` of the output.
* Space: **O(N · L)** — distances and the current path.
""",
            code=r"""
class WordLadderII {
public:
    std::vector<std::vector<std::string>> findLadders(const std::string& beginWord, const std::string& endWord,
                                                      const std::vector<std::string>& wordList) {
        MyHashSet<std::string> words;
        for (const std::string& w : wordList) words.insert(w);
        std::vector<std::vector<std::string>> ladders;
        if (!words.contains(endWord)) return ladders;
        words.insert(beginWord);
        MyHashMap<std::string, int> dist;
        dist[beginWord] = 0;
        std::queue<std::string> queue;
        queue.push(beginWord);
        while (!queue.empty() && !dist.contains(endWord)) {
            std::string w = queue.front();
            queue.pop();
            for (const std::string& next : neighbours(w, words)) {
                if (dist.putIfAbsent(next, dist.at(w) + 1)) queue.push(next);
            }
        }
        std::deque<std::string> path = {endWord};
        if (dist.contains(endWord)) walkBack(endWord, dist, words, path, ladders);
        return ladders;
    }

private:
    void walkBack(const std::string& word, const MyHashMap<std::string, int>& dist, const MyHashSet<std::string>& words,
                  std::deque<std::string>& path, std::vector<std::vector<std::string>>& out) {
        int d = dist.at(word);
        if (d == 0) {
            out.emplace_back(path.begin(), path.end());
            return;
        }
        for (const std::string& prev : neighbours(word, words)) {
            if (dist.getOrDefault(prev, -1) != d - 1) continue;
            path.push_front(prev);
            walkBack(prev, dist, words, path, out);
            path.pop_front();
        }
    }

    std::vector<std::string> neighbours(const std::string& word, const MyHashSet<std::string>& words) {
        std::vector<std::string> out;
        std::string c = word;
        for (int i = 0; i < std::ssize(c); ++i) {
            char old = c[i];
            for (char x = 'a'; x <= 'z'; ++x) {
                if (x == old) continue;
                c[i] = x;
                if (words.contains(c)) out.push_back(c);
            }
            c[i] = old;
        }
        return out;
    }
};
""",
            trace=r"""
const near = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
function run(s, e, list) {
  const W = [...new Set([s, ...list])], nodes = W.map(w => ({ id: w })), ed = []; W.forEach((a, i) => W.slice(i + 1).forEach(b => near(a, b) && ed.push([a, b])));
  A.step('Words that differ in one letter are neighbours.', A.graph('words', nodes, ed, { hl: { [s]: 'cur', [e]: 'alt' } }));
  if (!list.includes(e)) { A.step(`"${e}" is not in the list.`, A.graph('words', nodes, ed)); A.step('No sequence is possible.', A.text('Result', '[]', 'bad')); return; }
  const d = new Map([[s, 0]]); let L = [s];
  while (L.length && !d.has(e)) { const nx = []; for (const w of L) for (const x of W) if (near(w, x) && !d.has(x)) { d.set(x, d.get(w) + 1); nx.push(x); } A.step(`Distance ${d.get(nx[0]) ?? '–'}: ${nx.join(', ') || 'nothing new'}.`, A.graph('words', nodes, ed, { hl: Object.fromEntries([...d.keys()].map(w => [w, nx.includes(w) ? 'cur' : 'sel'])) }), A.map('distance', d)); L = nx; }
  const out = []; (function back(w, p) { if (!d.get(w)) { out.push(p); A.step(`Walking back to the start gives ${p.join(' → ')}.`, A.graph('words', nodes, ed, { hl: Object.fromEntries(p.map(x => [x, 'ok'])) }), A.arr('found', out.map(x => x.join(' ')), { noIdx: true })); return; } for (const x of W) if (near(w, x) && d.get(x) === d.get(w) - 1) back(x, [x, ...p]); })(e, [e]);
  A.step(`${out.length} shortest sequence${out.length === 1 ? '' : 's'}.`, A.grid('Result', out));
}
A.scenario('Two ladders', 'hit → cog', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']));
A.scenario('End word missing', 'hit → cog', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']));
""",
        ),
    ],
)
