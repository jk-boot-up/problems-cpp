"""292. Nim Game"""

PROBLEM = dict(
    num=292,
    slug='nim-game',
    title='Nim Game',
    diff='Easy',
    topic='Math',
    spec=r"""
There is a heap of `n` stones. Players alternate removing 1, 2 or 3 stones; whoever takes the last stone wins. You move first and both
players play optimally. Return `true` if you can win.

**Example**
```
n = 4 → false
n = 1 → true
n = 5 → true
```

**Constraints**
* `1 <= n <= 2^31 - 1`
""",
    test=r"""
static NimGame solution;

static void wins(int n, bool expected) { expectEqual(expected, solution.canWinNim(n)); }

TEST(winsTable) {
    wins(1, true);
    wins(2, true);
    wins(3, true);
    wins(4, false);
    wins(5, true);
    wins(8, false);
    wins(2147483647, true);
    wins(2147483644, false);
}

TEST(matchesGameTree) {
    std::vector<bool> win(60);
    for (int n = 1; n < 60; ++n)
        for (int k = 1; k <= 3 && k <= n; ++k)
            if (!win[n - k]) win[n] = true;
    for (int n = 1; n < 60; ++n) expectEqual(win[n], solution.canWinNim(n));
}
""",
    versions=[
        dict(
            name='Winning positions step by step',
            idea='A position wins if one of the three moves leads to a losing position.',
            approach=r"""
**Game theory by DP.** With 0 stones left, the player to move has lost. The two positions before that do not exist; they count as won, so that nobody wants to leave them. Compute all positions from small to large. Only the last three positions matter, so three variables are enough. The results show a pattern: every fourth position loses, which leads to the direct formula.

* Time: **O(n)** — one step per position.
* Space: **O(1)** — the last three positions.
""",
            code=r"""
class NimGame {
public:
    bool canWinNim(int n) {
        bool one = false, two = true, three = true;
        while (n-- > 0) {
            bool wins = !one || !two || !three;
            three = two;
            two = one;
            one = wins;
        }
        return one;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const W = ['lose']; A.step('No stone is left: the player to move has lost.', A.arr('position', W)); for (let s = 1; s <= n; s++) { const M = [1, 2, 3].filter(t => t <= s), g = M.find(t => W[s - t] === 'lose'); W.push(g ? 'win' : 'lose'); A.step(g ? `${s} stone${s > 1 ? 's' : ''}: take ${g} and leave ${s - g}, a losing position.` : `${s} stones: every move leads to a winning position for the opponent.`, A.arr('position', W, { hl: { ...Object.fromEntries(M.map(t => [s - t, W[s - t] === 'lose' ? 'ok' : 'sel'])), [s]: g ? 'cur' : 'bad' } })); } const o = W[n] === 'win'; A.step(o ? 'The first player wins.' : 'The first player loses.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Losing start', 'n = 8', () => run(8));
A.scenario('Winning start', 'n = 7', () => run(7));
""",
        ),
        dict(
            name='Multiples of four lose',
            idea='Multiples of 4 are losing positions: whatever you take, your opponent can make the total 4.',
            approach=r"""
**Pattern.** With 1–3 stones you take them all. With 4, every move leaves 1–3 for your opponent. In general, if `n % 4 != 0` take
`n % 4` stones to leave a multiple of 4; from a multiple of 4, whatever `k` you take, the opponent takes `4 - k`.

* Time: **O(1)** — one division with remainder.
* Space: **O(1)**.
""",
            code=r"""
class NimGame {
public:
    bool canWinNim(int n) { return n % 4 != 0; }
};
""",
            trace=r"""
function run(n) {
  const N = Math.max(n, 12), win = [false], hl = { 0: 'bad' };
  A.step('0 stones on your turn means the opponent took the last one: a loss. Build up from there.', A.arr('can win?', ['L'], { hl }));
  for (let i = 1; i <= N; i++) {
    win[i] = [1, 2, 3].some(k => k <= i && !win[i - k]); hl[i] = win[i] ? 'ok' : 'bad';
    if (i <= 5 || i % 4 === 0) A.step(win[i] ? `${i} stones: take ${[1, 2, 3].find(k => k <= i && !win[i - k])} to leave ${i - [1, 2, 3].find(k => k <= i && !win[i - k])}, a losing spot for them. Win.` : `${i} stones: every move leaves ${i - 3}–${i - 1}, all winning for them. Loss.`, A.arr('can win?', win.map(w => (w ? 'W' : 'L')), { hl }));
  }
  A.step(`The losses are exactly the multiples of 4. ${n} % 4 = ${n % 4}, so you ${n % 4 ? 'win' : 'lose'}.`, A.text('Result', String(n % 4 !== 0), n % 4 ? 'ok' : 'bad'));
}
A.scenario('Losing start', 'n = 8', () => run(8));
A.scenario('Winning start', 'n = 7', () => run(7));
""",
        ),
    ],
)
