"""488. Zuma Game"""

PROBLEM = dict(
    num=488,
    slug='zuma-game',
    title='Zuma Game',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Insert balls from `hand` anywhere into the row `board`. Groups of three or more equal neighbours vanish, and this can go on in a chain. Return the fewest balls needed to clear the board, or -1.

**Example**
```
board = "WRRBBW", hand = "RB"      → -1
board = "WWRRBBWW", hand = "WRBRW" → 2
board = "G", hand = "GGGGG"        → 2
```

**Constraints**
* up to `16` balls on the board and `5` in the hand
""",
    test=r"""
static ZumaGame solution;

TEST(examples) {
    expectEqual(-1, solution.findMinStep("WRRBBW", "RB"));
    expectEqual(2, solution.findMinStep("WWRRBBWW", "WRBRW"));
    expectEqual(2, solution.findMinStep("G", "GGGGG"));
    expectEqual(2, solution.findMinStep("RRWWRRBBRR", "WB"));
    expectEqual(-1, solution.findMinStep("WWBBWBBWW", "BB"));
}
""",
    versions=[
        dict(
            name='Depth-first over all insertions',
            idea='Try every ball at every place and keep the best result.',
            approach=r"""
**No pruning rules.** The recursion returns the fewest further balls for a board and a hand; a map stores the results, since the same state is reached in many orders.

* Time: **O((n + h)^h · n)** — all sequences of insertions, fewer with the memo.
* Space: **O(number of states)** — the memo and recursion.
""",
            code=r"""
class ZumaGame {
    MyHashMap<std::string, int> memo;

public:
    int findMinStep(const std::string& board, const std::string& hand) {
        std::string h = hand;
        std::sort(h.begin(), h.end());
        int best = solve(board, h);
        return best > std::ssize(hand) ? -1 : best;
    }

private:
    int solve(const std::string& board, const std::string& hand) {
        if (board.empty()) return 0;
        if (hand.empty()) return 100;
        std::string key = board + " " + hand;
        if (memo.contains(key)) return memo.at(key);
        int best = 100;
        for (int k = 0; k < std::ssize(hand); ++k) {
            if (k > 0 && hand[k] == hand[k - 1]) continue;
            std::string rest = hand.substr(0, k) + hand.substr(k + 1);
            for (int i = 0; i <= std::ssize(board); ++i)
                best = std::min(best, 1 + solve(collapse(board.substr(0, i) + hand[k] + board.substr(i)), rest));
        }
        memo[key] = best;
        return best;
    }

    std::string collapse(const std::string& s) {
        for (int i = 0, j; i < std::ssize(s); i = j) {
            for (j = i; j < std::ssize(s) && s[j] == s[i];) ++j;
            if (j - i >= 3) return collapse(s.substr(0, i) + s.substr(j));
        }
        return s;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(B, H) {
  const col = s => { for (let i = 0, j; i < s.length; i = j) { for (j = i; j < s.length && s[j] === s[i];) j++; if (j - i >= 3) return col(s.slice(0, i) + s.slice(j)); } return s; }, M = new Map(); let shown = 0; A.step('Try every ball at every place.', A.chars('board', B), A.chars('hand', H)); const f = (b, h) => { if (!b) return 0; if (!h) return 100; const K = `${b} ${h}`; if (M.has(K)) return M.get(K); let m = 100, g = ''; for (let k = 0; k < h.length; k++) { if (h[k] === h[k - 1]) continue; for (let i = 0; i <= b.length; i++) { const v = 1 + f(col(b.slice(0, i) + h[k] + b.slice(i)), h.slice(0, k) + h.slice(k + 1)); if (v < m) { m = v; g = `${h[k]} at ${i}`; } } } M.set(K, m); if (shown++ < 24) A.step(m >= 100 ? `Board ${b} with ${h}: no way to clear it.` : `Board ${b} with ${h}: ${m} ball${m > 1 ? 's' : ''}, first ${g}.`, A.chars('board', b), A.chars('hand', h), A.vars({ states: M.size })); return m; }; const r = f(B, [...H].sort().join('')); A.step(`${M.size} states were solved.`, A.vars({ states: M.size })); A.step(r >= 100 ? 'Impossible.' : `${r} balls.`, A.text('Result', r >= 100 ? -1 : r, r >= 100 ? 'bad' : 'ok'));
}
A.scenario('One ball on the board', '"G"', () => run('G', 'GGR'));
A.scenario('Two colours', '"RRBB"', () => run('RRBB', 'RB'));
""",
        ),
        dict(
            name='Breadth-first search with pruning',
            idea='Try useful insertions only: next to a ball of the same colour, or between two equal balls.',
            approach=r"""
**States and useful moves.** A state is the board plus the sorted hand; a breadth-first search finds the fewest moves. Inserting a ball matters only in front of an equal one, or as a separator between two equal balls. Everything else can be postponed. Visited states are stored in a set.

* Time: **O((n + h)^h · n)** — at most `h` insertions, each at one of about `n + h` places; pruning keeps it far smaller.
* Space: **O(number of states)** — the visited states.
""",
            code=r"""
class ZumaGame {
public:
    int findMinStep(const std::string& board, const std::string& hand) {
        std::string h = hand;
        std::sort(h.begin(), h.end());
        MyHashSet<std::string> seen;
        std::queue<std::vector<std::string>> queue;
        queue.push({board, h});
        for (int steps = 1; !queue.empty(); ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                std::vector<std::string> state = std::move(queue.front());
                queue.pop();
                const std::string& b = state[0];
                const std::string& balls = state[1];
                for (int k = 0; k < std::ssize(balls); ++k) {
                    char c = balls[k];
                    if (k > 0 && balls[k - 1] == c) continue;
                    std::string rest = balls.substr(0, k) + balls.substr(k + 1);
                    for (int i = 0; i < std::ssize(b); ++i) {
                        if (i > 0 && b[i - 1] == c) continue;  // same as inserting before this group
                        bool joins = b[i] == c, separates = i > 0 && b[i - 1] == b[i];
                        if (!joins && !separates) continue;
                        std::string next = collapse(b.substr(0, i) + c + b.substr(i));
                        if (next.empty()) return steps;
                        if (!rest.empty() && seen.insert(next + " " + rest)) queue.push({next, rest});
                    }
                }
            }
        }
        return -1;
    }

private:
    std::string collapse(const std::string& s) {
        for (int i = 0, j; i < std::ssize(s); i = j) {
            for (j = i; j < std::ssize(s) && s[j] == s[i];) ++j;
            if (j - i >= 3) return collapse(s.substr(0, i) + s.substr(j));
        }
        return s;
    }
};
""",
            trace=r"""
function run(B, H) {
  const col = s => { for (let i = 0, j; i < s.length; i = j) { for (j = i; j < s.length && s[j] === s[i];) j++; if (j - i >= 3) return col(s.slice(0, i) + s.slice(j)); } return s; }; const seen = new Set(), Q = [[B, [...H].sort().join(''), []]]; let R = null, n = 0; while (Q.length && !R) { const [b, h, p] = Q.shift(); for (let k = 0; k < h.length && !R; k++) { if (h[k] === h[k - 1]) continue; const r = h.slice(0, k) + h.slice(k + 1); for (let i = 0; i < b.length; i++) { if (b[i - 1] === h[k]) continue; if (b[i] !== h[k] && !(i && b[i - 1] === b[i])) continue; const w = b.slice(0, i) + h[k] + b.slice(i), x = col(w), q = [...p, { w, i, x, r, c: h[k] }]; n++; if (!x) { R = q; break; } if (r && !seen.has(x + ' ' + r)) { seen.add(x + ' ' + r); Q.push([x, r, q]); } } } } A.step('Search level by level for the shortest sequence of insertions.', A.chars('board', B), A.chars('hand', H)); A.step(`${n} insertions were tried, ${seen.size} different states were stored.`, A.vars({ insertions: n, states: seen.size })); if (!R) { const s = [...seen].slice(0, 8); A.step('For example, these states appear, but none can be cleared.', A.arr('board and hand left', s, { noIdx: true })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } R.forEach((m, i) => { A.step(`Insert ${m.c} at ${m.i}.`, A.chars('board', m.w, { hl: { [m.i]: 'ok' } }), A.chars('hand left', m.r)); A.step(m.x === m.w ? 'Nothing vanishes yet.' : m.x ? 'Groups of three vanish.' : 'Everything vanishes in a chain.', A.chars('board', m.x), A.vars({ used: i + 1 })); }); A.step(`${R.length} balls.`, A.text('Result', R.length, 'ok'));
}
A.scenario('Chain reaction', '"WWRRBBWW"', () => run('WWRRBBWW', 'WRBRW'));
A.scenario('Separate first', '"RRWWRRBBRR"', () => run('RRWWRRBBRR', 'WB'));
A.scenario('Not enough balls', '"WRRBBW"', () => run('WRRBBW', 'RB'));
""",
        ),
    ],
)
