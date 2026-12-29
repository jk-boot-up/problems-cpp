"""773. Sliding Puzzle"""

PROBLEM = dict(
    num=773,
    slug='sliding-puzzle',
    title='Sliding Puzzle',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
On a 2 × 3 board with the tiles 1 to 5 and the empty square 0, one move swaps 0 with a neighbour. Return the fewest moves to reach `[[1,2,3],[4,5,0]]`, or -1.

**Example**
```
[[1,2,3],[4,0,5]] → 1
[[1,2,3],[5,4,0]] → -1
[[4,1,2],[5,0,3]] → 5
```

**Constraints**
* a permutation of `0 … 5`
""",
    test=r"""
static SlidingPuzzle solution;

TEST(examples) {
    expectEqual(1, solution.slidingPuzzle({{1, 2, 3}, {4, 0, 5}}));
    expectEqual(-1, solution.slidingPuzzle({{1, 2, 3}, {5, 4, 0}}));
    expectEqual(5, solution.slidingPuzzle({{4, 1, 2}, {5, 0, 3}}));
    expectEqual(0, solution.slidingPuzzle({{1, 2, 3}, {4, 5, 0}}));
    expectEqual(14, solution.slidingPuzzle({{3, 2, 4}, {1, 5, 0}}));
}
""",
    versions=[
        dict(
            name='Iterative deepening with a lower bound',
            idea='Search in depth with a growing limit and cut branches that cannot make it.',
            approach=r"""
**IDA\*.** Every tile must travel at least its Manhattan distance. A depth-first search with a move limit gives up when the moves so far plus this bound exceed the limit. If it fails, raise the limit. The number of inversions tells in advance whether a board can be solved: for three columns it must be even.

* Time: **O(b^d)** — `d` moves with branching factor `b` below 2; the bound cuts most branches.
* Space: **O(d)** — recursion depth.
""",
            code=r"""
class SlidingPuzzle {
    inline static const std::vector<std::vector<int>> NEXT = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};

public:
    int slidingPuzzle(const std::vector<std::vector<int>>& board) {
        std::vector<int> a(6);
        for (int i = 0; i < 6; ++i) a[i] = board[i / 3][i % 3];
        int inversions = 0, zero = 0;
        for (int i = 0; i < 6; ++i) {
            if (a[i] == 0) zero = i;
            for (int j = 0; j < i; ++j)
                if (a[i] > 0 && a[j] > a[i]) ++inversions;
        }
        if (inversions % 2 == 1) return -1;
        for (int limit = 0;; ++limit)
            if (search(a, zero, -1, limit)) return limit;
    }

private:
    bool search(std::vector<int>& a, int zero, int from, int left) {
        int bound = 0;
        for (int i = 0; i < 6; ++i)
            if (a[i] > 0) bound += std::abs(i / 3 - (a[i] - 1) / 3) + std::abs(i % 3 - (a[i] - 1) % 3);
        if (bound == 0) return true;
        if (bound > left) return false;
        for (int to : NEXT[zero]) {
            if (to == from) continue;
            a[zero] = a[to];
            a[to] = 0;
            bool solved = search(a, to, zero, left - 1);
            a[to] = a[zero];
            a[zero] = 0;
            if (solved) return true;
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  const X = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]], a = [...s].map(Number), G = () => A.grid('board', [a.slice(0, 3), a.slice(3)].map(r => r.map(x => x || ''))), B = () => a.reduce((t, x, i) => t + (x ? Math.abs(Math.floor(i / 3) - Math.floor((x - 1) / 3)) + Math.abs(i % 3 - (x - 1) % 3) : 0), 0); let v = 0; a.forEach((x, i) => a.slice(0, i).forEach(y => { if (x && y > x) v++; })); A.step(`${v} inversion${v === 1 ? '' : 's'}: ${v % 2 ? 'odd' : 'even'}.`, G()); A.step('Only boards with an even number of inversions can be solved.', G()); if (v % 2) { A.step('This one is odd, so no search is needed.', A.vars({ inversions: v })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } let n = 0; const W = []; const f = (z, p, l) => { n++; const b = B(); if (!b) return true; if (b > l) return false; for (const k of X[z]) { if (k === p) continue; const t = a[k]; a[z] = t; a[k] = 0; W.push(t); if (f(k, z, l - 1)) return true; W.pop(); a[k] = t; a[z] = 0; } return false; }; for (let l = 0; ; l++) { n = 0; const b = B(), S = a.slice(), o = f(a.indexOf(0), -1, l); if (l >= b || l === 0) A.step(`Limit ${l}: ${o ? 'solved' : 'not solved'} after looking at ${n} board${n > 1 ? 's' : ''}. The start needs at least ${b} moves.`, G(), A.vars({ limit: l, 'boards looked at': n })); if (o) { A.step(`Slide the tiles ${W.join(', ')}.`, A.arr('tiles', W, { noIdx: true })); A.step(`${l} moves.`, A.text('Result', l, 'ok')); return; } }
}
A.scenario('Five moves', '[[4,1,2],[5,0,3]]', () => run('412503'));
A.scenario('Limit raised several times', '[[3,2,4],[1,5,0]]', () => run('324150'));
A.scenario('Cannot be solved', '[[1,2,3],[5,4,0]]', () => run('123540'));
""",
        ),
        dict(
            name='BFS over boards as text',
            idea='Every board is a node; a move of the empty square leads to a neighbour.',
            approach=r"""
**Shortest path.** Write the board as a string of six characters. The neighbours of each index are fixed. Breadth-first search visits the boards in the order of their distance. There are only `6! = 720` boards, and half of them can never be solved.

* Time: **O((m · n)!)** — all boards in the worst case; 720 here.
* Space: **O((m · n)!)** — the visited boards.
""",
            code=r"""
class SlidingPuzzle {
public:
    int slidingPuzzle(const std::vector<std::vector<int>>& board) {
        std::vector<std::vector<int>> next = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};
        std::string text;
        for (const std::vector<int>& row : board)
            for (int x : row) text += std::to_string(x);
        std::string start = text;
        MyHashSet<std::string> seen;
        seen.insert(start);
        std::queue<std::string> queue;
        queue.push(start);
        for (int moves = 0; !queue.empty(); ++moves) {
            for (int left = std::ssize(queue); left > 0; --left) {
                std::string s = std::move(queue.front());
                queue.pop();
                if (s == "123450") return moves;
                int zero = static_cast<int>(s.find('0'));
                for (int to : next[zero]) {
                    std::string a = s;
                    a[zero] = a[to];
                    a[to] = '0';
                    std::string t = a;
                    if (seen.contains(t)) continue;
                    seen.insert(t);
                    queue.push(std::move(t));
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(s) {
  const X = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]], P = { [s]: null }, G = (t, c = {}) => A.grid('board', [[...t.slice(0, 3)], [...t.slice(3)]].map(r => r.map(x => (x === '0' ? '' : x))), { hl: c }); let L = [s]; A.step('Start board.', G(s)); for (let d = 1; L.length; d++) { const N = []; for (const t of L) { const z = t.indexOf('0'); for (const k of X[z]) { const a = [...t]; a[z] = a[k]; a[k] = '0'; const u = a.join(''); if (!(u in P)) { P[u] = t; N.push(u); } } } L = N; if (!N.length) break; A.step(`${d} move${d > 1 ? 's' : ''}: ${N.length} new board${N.length > 1 ? 's' : ''}.`, A.arr('new boards', N.slice(0, 8), { noIdx: true, hl: { [N.indexOf('123450')]: 'ok' } }), A.vars({ 'boards seen': Object.keys(P).length })); if (N.includes('123450')) { const w = []; for (let t = '123450'; t; t = P[t]) w.unshift(t); w.slice(1).forEach((t, i) => A.step(`The way, move ${i + 1}: tile ${t[w[i].indexOf('0')]} slides.`, G(t, { [`${Math.floor(w[i].indexOf('0') / 3)},${w[i].indexOf('0') % 3}`]: 'ok' }))); A.step(`${d} moves.`, A.text('Result', d, 'ok')); return; } } A.step('All reachable boards were seen, the target is not among them.', A.text('Result', -1, 'bad'));
}
A.scenario('Five moves', '[[4,1,2],[5,0,3]]', () => run('412503'));
A.scenario('Cannot be solved', '[[1,2,3],[5,4,0]]', () => run('123540'));
""",
        ),
    ],
)
