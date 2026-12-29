"""127. Word Ladder"""

PROBLEM = dict(
    num=127,
    slug='word-ladder',
    title='Word Ladder',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
A **transformation sequence** from `beginWord` to `endWord` changes one letter at a time, and every word after the first must be in
`wordList`. Return the number of words in the **shortest** such sequence, or `0` if none exists.

**Example 1**
```
Input:  beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: 5   (hit → hot → dot → dog → cog)
```

**Example 2**
```
Input:  same, but without "cog"
Output: 0
```

**Constraints**
* `1 <= beginWord.length <= 10`; `1 <= wordList.length <= 5000`; lowercase letters.
""",
    test=r"""
static WordLadder solution;

TEST(reachable) { expectEqual(5, solution.ladderLength("hit", "cog", {"hot", "dot", "dog", "lot", "log", "cog"})); }

TEST(endMissing) { expectEqual(0, solution.ladderLength("hit", "cog", {"hot", "dot", "dog", "lot", "log"})); }

TEST(oneStep) { expectEqual(2, solution.ladderLength("a", "c", {"a", "b", "c"})); }
""",
    versions=[
        dict(
            name='One-directional BFS',
            idea='BFS from the begin word, one level per transformation, until the end word appears.',
            approach=r"""
**Plain BFS.** Level by level, generate every one-letter change of every word in the queue; keep those in the word set (removing
them to mark as visited).

* Time: **O(N·L·26)** — each word is dequeued once.
* Space: **O(N)** — the word set and the queue.
""",
            code=r"""
class WordLadder {
public:
    int ladderLength(const std::string& beginWord, const std::string& endWord,
                     const std::vector<std::string>& wordList) {
        MyHashSet<std::string> words;
        for (const std::string& w : wordList) words.insert(w);
        if (!words.contains(endWord)) return 0;
        std::queue<std::string> queue;
        queue.push(beginWord);
        for (int length = 1; !queue.empty(); ++length) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::string w = std::move(queue.front());
                queue.pop();
                if (w == endWord) return length;
                std::string chars = w;
                for (int i = 0; i < std::ssize(chars); ++i) {
                    char original = chars[i];
                    for (char c = 'a'; c <= 'z'; ++c) {
                        chars[i] = c;
                        std::string candidate = chars;
                        if (words.erase(candidate)) queue.push(candidate);
                    }
                    chars[i] = original;
                }
            }
        }
        return 0;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(begin, end, list) {
  const all = [begin, ...list.filter(w => w !== begin)], nodes = all.map(w => ({ id: w, label: w }));
  const d1 = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
  const edges = []; all.forEach((a, i) => all.forEach((b, j) => i < j && d1(a, b) && edges.push([a, b])));
  const words = new Set(list), seen = { [begin]: 'cur' }; let q = [begin];
  for (let len = 1; q.length; len++) {
    if (q.includes(end)) { A.step(`Reached ${end}: the ladder has ${len} words.`, A.graph('word graph', nodes, edges, { hl: { ...seen, [end]: 'ok' } }), A.text('Result', len, 'ok')); return; }
    const nq = [];
    for (const w of q) for (let i = 0; i < w.length; i++) for (let c = 97; c < 123; c++) { const cand = w.slice(0, i) + String.fromCharCode(c) + w.slice(i + 1); if (words.has(cand)) { words.delete(cand); nq.push(cand); seen[cand] = 'sel'; } }
    A.step(`Level ${len + 1}: ${nq.join(', ') || 'nothing new'}.`, A.graph('word graph', nodes, edges, { hl: seen }));
    q = nq;
  }
  A.step('Not reachable.', A.text('Result', 0, 'bad'));
}
A.scenario('hit → cog', 'wordList = [hot,dot,dog,lot,log,cog]', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']));
""",
        ),
        dict(
            name='Bidirectional BFS',
            idea='Search outward from both ends at once; the frontiers meet in the middle after far fewer expansions.',
            approach=r"""
**Bidirectional BFS.** Keep two frontier sets, from the start and from the end, in `MyHashSet`s. Always expand the **smaller**
frontier by trying every one-letter change; if a change lands in the other frontier, the ladders meet. Expanding the smaller side
keeps the number of generated words low.

* Time: **O(N·L·26)** — each word is expanded at most once, trying 26 letters at each of L positions.
* Space: **O(N)** — the word set and the frontiers.
""",
            code=r"""
class WordLadder {
public:
    int ladderLength(const std::string& beginWord, const std::string& endWord,
                     const std::vector<std::string>& wordList) {
        MyHashSet<std::string> words;
        for (const std::string& w : wordList) words.insert(w);
        if (!words.contains(endWord)) return 0;
        MyHashSet<std::string> front;
        MyHashSet<std::string> back;
        front.insert(beginWord);
        back.insert(endWord);
        words.erase(beginWord);
        words.erase(endWord);
        for (int length = 2; !front.empty(); ++length) {
            if (std::ssize(front) > std::ssize(back)) {
                MyHashSet<std::string> t = front;
                front = back;
                back = t;
            }
            MyHashSet<std::string> next;
            for (const std::string& w : front) {
                std::string chars = w;
                for (int i = 0; i < std::ssize(chars); ++i) {
                    char original = chars[i];
                    for (char c = 'a'; c <= 'z'; ++c) {
                        chars[i] = c;
                        std::string candidate = chars;
                        if (back.contains(candidate)) return length;
                        if (words.erase(candidate)) next.insert(candidate);
                    }
                    chars[i] = original;
                }
            }
            front = next;
        }
        return 0;
    }
};
""",
            trace=r"""
function run(begin, end, list) {
  const all = [begin, ...list.filter(w => w !== begin)], nodes = all.map(w => ({ id: w, label: w }));
  const d1 = (a, b) => [...a].filter((c, i) => c !== b[i]).length === 1;
  const edges = []; all.forEach((a, i) => all.forEach((b, j) => i < j && d1(a, b) && edges.push([a, b])));
  const words = new Set(list); words.delete(begin); words.delete(end);
  let front = new Set([begin]), back = new Set([end]); const fromStart = new Set([begin]), fromEnd = new Set([end]);
  const hl = () => Object.fromEntries([...fromStart].map(w => [w, 'sel']).concat([...fromEnd].map(w => [w, 'alt'])));
  A.step('Search from both ends at once: blue grows from the start, purple from the end.', A.graph('word graph', nodes, edges, { hl: hl() }));
  for (let len = 2; front.size; len++) {
    let swapped = false;
    if (front.size > back.size) { [front, back] = [back, front]; swapped = true; }
    const startSide = fromStart.has([...front][0]);
    const next = new Set();
    for (const w of front) for (let i = 0; i < w.length; i++) for (let c = 97; c < 123; c++) {
      const cand = w.slice(0, i) + String.fromCharCode(c) + w.slice(i + 1);
      if (back.has(cand)) { A.step(`${w} is one letter from ${cand}, which the other search already reached. The searches meet. The ladder has ${len} words.`, A.graph('word graph', nodes, edges, { hl: { ...hl(), [w]: 'ok', [cand]: 'ok' } }), A.text('Result', len, 'ok')); return; }
      if (words.has(cand)) { words.delete(cand); next.add(cand); (startSide ? fromStart : fromEnd).add(cand); }
    }
    A.step(`Expand the smaller frontier, from the ${startSide ? 'start' : 'end'} side${swapped ? ' (swapped)' : ''}: it reaches ${[...next].join(', ') || 'nothing new'}.`, A.graph('word graph', nodes, edges, { hl: hl() }));
    front = next;
  }
  A.step('The frontiers never met, so the answer is 0.', A.text('Result', 0, 'bad'));
}
A.scenario('hit → cog', 'wordList = [hot,dot,dog,lot,log,cog]', () => run('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']));
""",
        ),
    ],
)
