"""1025. Divisor Game"""

PROBLEM = dict(
    num=1025,
    slug='divisor-game',
    title='Divisor Game',
    diff='Easy',
    topic='Math',
    spec=r"""
A number `n` is on the board. The player whose turn it is chooses `x` with `0 < x < n` that divides `n` and replaces `n` by `n - x`. Whoever cannot move loses. Alice begins; both play perfectly. Return whether she wins.

**Example**
```
2 → true
3 → false
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static DivisorGame solution;

TEST(examples) {
    expectTrue(solution.divisorGame(2));
    expectFalse(solution.divisorGame(3));
    expectFalse(solution.divisorGame(1));
    expectTrue(solution.divisorGame(1000));
    expectFalse(solution.divisorGame(999));
}
""",
    versions=[
        dict(
            name='Table of winning numbers',
            idea='A number is won if some move leads to a lost one.',
            approach=r"""
**Game DP.** Compute from small to large: `wins[m]` is true if a divisor `x` exists with `wins[m - x]` false. The table makes the pattern of even and odd visible.

* Time: **O(n²)** — all candidates `x` for every number.
* Space: **O(n)** — the table.
""",
            code=r"""
class DivisorGame {
public:
    bool divisorGame(int n) {
        std::vector<bool> wins(n + 1);
        for (int m = 2; m <= n; ++m)
            for (int x = 1; x < m && !wins[m]; ++x) wins[m] = m % x == 0 && !wins[m - x];
        return wins[n];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n) {
  const W = new Array(n + 1).fill(''); W[1] = 'L'; A.step('With 1, no move is possible: lost (L).', A.arr('won or lost', W, { hl: { 1: 'bad' } })); for (let m = 2; m <= n; m++) { const D = [...Array(m - 1).keys()].map(i => i + 1).filter(x => m % x === 0), x = D.find(d => W[m - d] === 'L'); W[m] = x ? 'W' : 'L'; A.step(x ? `${m}: subtract ${x}, the opponent loses with ${m - x}.` : `${m}: the moves ${D.join(', ')} all lead to won numbers.`, A.arr('won or lost', W, { hl: { ...Object.fromEntries(D.map(d => [m - d, 'alt'])), [m]: x ? 'ok' : 'bad' } })); } const o = W[n] === 'W'; A.step(`${o ? 'Alice' : 'Bob'} wins.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Nine', 'n = 9', () => run(9));
""",
        ),
        dict(
            name='Even numbers win',
            idea='Whoever has an even number can always hand over an odd one.',
            approach=r"""
**Parity as an invariant.** An odd number has only odd divisors, so subtracting one always gives an even number. With an even number, choose `x = 1` and hand over an odd one. So the player with even numbers never gets an odd one, and the loser sits before the odd number 1.

* Time: **O(1)** — one test.
* Space: **O(1)**
""",
            code=r"""
class DivisorGame {
public:
    bool divisorGame(int n) { return n % 2 == 0; }
};
""",
            trace=r"""
function run(n) {
  const o = n % 2 === 0; let m = n, a = true; const S = [n]; A.step(`Alice has ${n}, an ${o ? 'even' : 'odd'} number.`, A.arr('numbers', S, { noIdx: true })); while (m > 1) { let x = 1; if (m % 2) { x = 1; for (let d = m - 1; d > 1; d--) if (m % d === 0) { x = d; break; } } const p = m; m -= x; S.push(m); A.step(`${a ? 'Alice' : 'Bob'}: ${p} is ${p % 2 ? 'odd, all its divisors are odd' : 'even, subtract 1'}. ${p} − ${x} = ${m}.`, A.arr('numbers', S, { noIdx: true, hl: Object.fromEntries(S.map((y, i) => [i, y % 2 ? 'bad' : 'ok'])) })); a = !a; } A.step(`${a ? 'Alice' : 'Bob'} has 1 and cannot move.`, A.arr('numbers', S, { noIdx: true, hl: { [S.length - 1]: 'bad' } })); A.step(`${o ? 'Alice' : 'Bob'} wins.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Even number', 'n = 10', () => run(10));
A.scenario('Odd number', 'n = 9', () => run(9));
""",
        ),
    ],
)
