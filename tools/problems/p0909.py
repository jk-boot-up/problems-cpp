"""909. Snakes and Ladders"""

PROBLEM = dict(
    num=909,
    slug='snakes-and-ladders',
    title='Snakes and Ladders',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
An `n × n` board is numbered `1..n²` in a **boustrophedon** pattern starting at the bottom-left (row direction alternates). From
square `cur`, a die roll moves you to any of `cur+1 .. min(cur+6, n²)`. If that square has `board[r][c] != -1`, you must take the
snake or ladder to that square (only one per move). Return the fewest rolls to reach `n²`, or `-1`.

**Example**
```
Input:  board = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],
                 [-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
Output: 4
```

**Constraints**
* `2 <= n <= 20`; squares 1 and n² have no snake or ladder.
""",
    test=r"""
static SnakesAndLadders solution;

TEST(example) {
    std::vector<std::vector<int>> board = {{-1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1},
                                           {-1, -1, -1, -1, -1, -1}, {-1, 35, -1, -1, 13, -1},
                                           {-1, -1, -1, -1, -1, -1}, {-1, 15, -1, -1, -1, -1}};
    expectEqual(4, solution.snakesAndLadders(board));
}

TEST(small) { expectEqual(1, solution.snakesAndLadders({{-1, -1}, {-1, 3}})); }

TEST(plainBoard) { expectEqual(2, solution.snakesAndLadders({{-1, -1, -1}, {-1, -1, -1}, {-1, -1, -1}})); }
""",
    versions=[
        dict(
            name='Update until nothing changes',
            idea='Improve the number of throws for every square in repeated rounds.',
            approach=r"""
**Relaxation (Bellman–Ford).** All squares begin with an unknown distance, only square 1 with 0. In each round, every known square improves the six targets behind it. When a round changes nothing, all distances are final. A breadth-first search needs to look at each square only once.

* Time: **O(n² · r)** — `r` rounds over all squares; `r` is at most the largest number of throws plus one.
* Space: **O(n²)** — one distance per square.
""",
            code=r"""
class SnakesAndLadders {
public:
    int snakesAndLadders(const std::vector<std::vector<int>>& board) {
        int n = std::ssize(board), goal = n * n, unknown = goal + 1;
        std::vector<int> throwsTo(goal + 1, unknown);
        throwsTo[1] = 0;
        bool changed = true;
        while (changed) {
            changed = false;
            for (int square = 1; square < goal; ++square) {
                if (throwsTo[square] == unknown) continue;
                for (int next = square + 1; next <= std::min(square + 6, goal); ++next) {
                    int row = (next - 1) / n, column = (next - 1) % n;
                    int jump = board[n - 1 - row][row % 2 == 0 ? column : n - 1 - column];
                    int end = jump > 0 ? jump : next;
                    if (throwsTo[square] + 1 >= throwsTo[end]) continue;
                    throwsTo[end] = throwsTo[square] + 1;
                    changed = true;
                }
            }
        }
        return throwsTo[goal] == unknown ? -1 : throwsTo[goal];
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(B) {
  const n = B.length, g = n * n, D = new Array(g + 1).fill(Infinity); D[1] = 0; const P = q => { const r = Math.floor((q - 1) / n), c = (q - 1) % n; return [n - 1 - r, r % 2 ? n - 1 - c : c]; }, J = q => { const [a, b] = P(q); return B[a][b] > 0 ? B[a][b] : q; }; const V = h => { const G = B.map(r => r.map(() => '')), H = {}; for (let q = 1; q <= g; q++) { const [a, b] = P(q); G[a][b] = `${q}${J(q) !== q ? `→${J(q)}` : ''}: ${D[q] === Infinity ? '?' : D[q]}`; if (h[q]) H[`${a},${b}`] = h[q]; } return A.grid('square: throws', G, { hl: H }); }; A.step('Only square 1 is known.', V({ 1: 'ok' })); for (let r = 1; ; r++) { let ch = false; for (let q = 1; q < g; q++) { if (D[q] === Infinity) continue; const I = {}; for (let x = q + 1; x <= Math.min(q + 6, g); x++) { const e = J(x); if (D[q] + 1 < D[e]) { D[e] = D[q] + 1; I[e] = 'ok'; ch = true; } } if (Object.keys(I).length) A.step(`Round ${r}, square ${q}: improve ${Object.keys(I).join(', ')} to ${D[q] + 1}.`, V({ ...I, [q]: 'cur' })); } if (!ch) { A.step(`Round ${r} changes nothing.`, V({})); break; } } const z = D[g] === Infinity ? -1 : D[g]; A.step(`${z} throws.`, A.text('Result', z, 'ok'));
}
A.scenario('Ladder and snake', '2 → 15 and 14 → 3', () => run([[-1, -1, -1, -1], [-1, 3, -1, -1], [-1, -1, -1, -1], [-1, 15, -1, -1]]));
""",
        ),
        dict(
            name='BFS over squares',
            idea='Each square is a node with edges to the next six squares (after following a snake or ladder); BFS finds the fewest rolls.',
            approach=r"""
**BFS.** Convert a square number to `(row, col)`: `row = n - 1 - (s - 1) / n`, `col = (s - 1) % n`, mirrored on every other row.
BFS from square 1; neighbours are the next six squares after following any snake or ladder. The first time `n²` is dequeued gives the
minimum number of rolls.

* Time: **O(n²)** — each square is visited once with six edges.
* Space: **O(n²)** — the distance array.
""",
            code=r"""
class SnakesAndLadders {
public:
    int snakesAndLadders(const std::vector<std::vector<int>>& board) {
        int n = std::ssize(board), target = n * n;
        std::vector<int> dist(target + 1, -1);
        dist[1] = 0;
        std::queue<int> queue;
        queue.push(1);
        while (!queue.empty()) {
            int s = queue.front();
            queue.pop();
            if (s == target) return dist[s];
            for (int next = s + 1; next <= std::min(s + 6, target); ++next) {
                int r = n - 1 - (next - 1) / n, c = (next - 1) % n;
                if ((n - 1 - r) % 2 == 1) c = n - 1 - c;
                int dest = board[r][c] == -1 ? next : board[r][c];
                if (dist[dest] == -1) {
                    dist[dest] = dist[s] + 1;
                    queue.push(dest);
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(board) {
  const n = board.length, T = n * n, pos = s => { const r = n - 1 - Math.floor((s - 1) / n); let c = (s - 1) % n; if ((n - 1 - r) % 2) c = n - 1 - c; return [r, c]; };
  const label = board.map(r => r.slice());
  for (let s = 1; s <= T; s++) { const [r, c] = pos(s); label[r][c] = board[r][c] === -1 ? s : `${s}→${board[r][c]}`; }
  const dist = new Array(T + 1).fill(-1); dist[1] = 0; let q = [1];
  const hl = () => { const o = []; for (let s = 1; s <= T; s++) if (dist[s] >= 0) { const [r, c] = pos(s); o.push([`${r},${c}`, dist[s] === 0 ? 'cur' : 'ok']); } return o; };
  A.step('Squares are numbered from the bottom-left, snaking back and forth. "a→b" marks a snake or ladder. Breadth-first search from square 1.', A.grid('board', label, { hl: hl() }));
  while (q.length) {
    const nq = [];
    for (const s of q) for (let nx = s + 1; nx <= Math.min(s + 6, T); nx++) { const [r, c] = pos(nx); const d = board[r][c] === -1 ? nx : board[r][c]; if (dist[d] === -1) { dist[d] = dist[s] + 1; nq.push(d); } }
    if (!nq.length) break;
    const rolls = dist[nq[0]];
    A.step(`After ${rolls} roll${rolls > 1 ? 's' : ''} we can stand on squares ${nq.sort((a, b) => a - b).join(', ')}.${dist[T] >= 0 ? ` That includes square ${T}.` : ''}`, A.grid('board', label, { hl: hl() }), A.vars({ rolls }));
    if (dist[T] >= 0) break;
    q = nq;
  }
  A.step(dist[T] >= 0 ? `The minimum number of rolls is ${dist[T]}.` : 'The last square is unreachable.', A.text('Result', dist[T], dist[T] >= 0 ? 'ok' : 'bad'));
}
A.scenario('4 × 4 board', 'a ladder 2 → 15 and a snake 14 → 3', () => run([[-1, -1, -1, -1], [-1, 3, -1, -1], [-1, -1, -1, -1], [-1, 15, -1, -1]]));
""",
        ),
    ],
)
