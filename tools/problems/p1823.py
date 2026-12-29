"""1823. Find the Winner of the Circular Game"""

PROBLEM = dict(
    num=1823,
    slug='find-the-winner-of-the-circular-game',
    title='Find the Winner of the Circular Game',
    diff='Medium',
    topic='Recursion',
    spec=r"""
Friends 1 to `n` sit in a circle. Starting at friend 1, count `k` friends clockwise including the start; the last one counted leaves. Continue from the next friend until one is left. Return the winner.

**Example**
```
n = 5, k = 2 → 3
n = 6, k = 5 → 1
```

**Constraints**
* `1 <= k <= n <= 500`
""",
    test=r"""
static CircularGameWinner solution;

TEST(examples) {
    expectEqual(3, solution.findTheWinner(5, 2));
    expectEqual(1, solution.findTheWinner(6, 5));
    expectEqual(1, solution.findTheWinner(1, 1));
    expectEqual(7, solution.findTheWinner(7, 1));
}
""",
    versions=[
        dict(
            name='Simulate with a queue',
            idea='Move k − 1 friends to the back of a queue, then remove the next one.',
            approach=r"""
**Play the game.** The front of the queue is where counting starts. Friends who are counted but stay go to the back.

* Time: **O(n · k)** — `k` moves for each friend who leaves.
* Space: **O(n)** — the queue.
""",
            code=r"""
class CircularGameWinner {
public:
    int findTheWinner(int n, int k) {
        std::queue<int> circle;
        for (int i = 1; i <= n; ++i) circle.push(i);
        while (std::ssize(circle) > 1) {
            for (int i = 1; i < k; ++i) {
                const int front = circle.front();
                circle.pop();
                circle.push(front);
            }
            circle.pop();
        }
        return circle.front();
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, k) {
  const q = Array.from({ length: n }, (_, i) => i + 1); A.step('The front of the queue is counted first.', A.arr('queue', q));
  while (q.length > 1) { for (let i = 1; i < k; i++) q.push(q.shift()); A.step(`Count ${k}: friend ${q[0]} must leave.`, A.arr('queue', q, { hl: { 0: 'bad' } })); q.shift(); }
  A.step(`Friend ${q[0]} wins.`, A.arr('queue', q, { hl: { 0: 'ok' } }), A.text('Result', q[0], 'ok'));
}
A.scenario('Every second friend leaves', 'n = 5, k = 2', () => run(5, 2));
""",
        ),
        dict(
            name='Josephus formula',
            idea="Work backwards from the last survivor: with each friend added, the winner's index shifts by k.",
            approach=r"""
**Undo the renumbering.** With one friend, the winner has index 0. If the winner among `m - 1` friends has index `w`, then in the circle of `m` friends, where the count started `k` places earlier, the index is `(w + k) % m`. Build up from 1 to `n`.

* Time: **O(n)** — one step per friend.
* Space: **O(1)**
""",
            code=r"""
class CircularGameWinner {
public:
    int findTheWinner(int n, int k) {
        int winner = 0;
        for (int m = 2; m <= n; ++m) winner = (winner + k) % m;
        return winner + 1;
    }
};
""",
            trace=r"""
function run(n, k) {
  let w = 0; A.step('With one friend, index 0 wins.', A.arr('circle', [0], { hl: { 0: 'ok' } }));
  for (let m = 2; m <= n; m++) { const o = w; w = (w + k) % m; A.step(`With ${m} friends: (${o} + ${k}) mod ${m} = ${w}.`, A.arr('circle', [...Array(m).keys()], { hl: { [w]: 'ok' } }), A.vars({ m, winner: w })); }
  A.step(`Index ${w} is friend ${w + 1}.`, A.text('Result', w + 1, 'ok'));
}
A.scenario('Every second friend leaves', 'n = 5, k = 2', () => run(5, 2));
A.scenario('Large step', 'n = 6, k = 5', () => run(6, 5));
""",
        ),
    ],
)
