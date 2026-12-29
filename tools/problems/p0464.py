"""464. Can I Win"""

PROBLEM = dict(
    num=464,
    slug='can-i-win',
    title='Can I Win',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Two players take turns choosing a number from `1` to `maxChoosableInteger`; each number can be used only once. Whoever first brings the sum to `desiredTotal` or more wins. Return whether the first player can force a win.

**Example**
```
10, 11 → false
10, 0  → true
10, 1  → true
```

**Constraints**
* `1 <= maxChoosableInteger <= 20`, `0 <= desiredTotal <= 300`
""",
    test=r"""
static CanIWin solution;

TEST(examples) {
    expectFalse(solution.canIWin(10, 11));
    expectTrue(solution.canIWin(10, 0));
    expectTrue(solution.canIWin(10, 1));
    expectFalse(solution.canIWin(4, 11));
    expectTrue(solution.canIWin(4, 6));
    expectFalse(solution.canIWin(5, 16));
}
""",
    versions=[
        dict(
            name='Plain game search',
            idea='The same rules without remembering any position.',
            approach=r"""
**Recursion.** The same set of used numbers appears in many different orders and is solved again every time.

* Time: **O(n!)** — all orders of the numbers in the worst case.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class CanIWin {
public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) {
        if (desiredTotal <= 0) return true;
        if (maxChoosableInteger * (maxChoosableInteger + 1) / 2 < desiredTotal) return false;
        std::vector<bool> used(maxChoosableInteger + 1);
        return wins(used, desiredTotal);
    }

private:
    bool wins(std::vector<bool>& used, int missing) {
        for (int x = std::ssize(used) - 1; x > 0; --x) {
            if (used[x]) continue;
            if (x >= missing) return true;
            used[x] = true;
            bool win = !wins(used, missing - x);
            used[x] = false;
            if (win) return true;
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, t) {
  const O = []; let c = 0; A.step(`Reach ${t} with the numbers 1 to ${n}.`, A.vars({ total: t })); const f = m => { c++; for (let x = n; x; x--) { if (O.includes(x)) continue; if (x >= m) { A.step(`${m} missing: ${x} is enough. This player wins.`, A.arr('chosen so far', [...O, x], { noIdx: true, hl: { [O.length]: 'ok' } }), A.vars({ positions: c })); return true; } O.push(x); const w = !f(m - x); O.pop(); if (w) { A.step(`${m} missing: ${x} leads to a lost position for the other player.`, A.arr('chosen so far', [...O, x], { noIdx: true, hl: { [O.length]: 'ok' } }), A.vars({ positions: c })); return true; } } A.step(`${m} missing: every choice loses.`, A.arr('chosen so far', O, { noIdx: true }), A.vars({ positions: c })); return false; }; const r = f(t); A.step(r ? 'The first player can force a win.' : 'The second player wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('A forced win', 'numbers to 4, total 6', () => run(4, 6));
A.scenario('A lost start', 'numbers to 4, total 5', () => run(4, 5));
""",
        ),
        dict(
            name='Memory per set of used numbers',
            idea='The set of used numbers determines the total, so it is the complete state of the game.',
            approach=r"""
**Win and loss positions.** A position is won if some free number reaches the total at once or leads to a lost position for the opponent. Sets of used numbers are bitmasks; each result is stored. If even the sum of all numbers is too small, nobody wins.

* Time: **O(n · 2^n)** — `n` choices for each set.
* Space: **O(2^n)** — one result per set.
""",
            code=r"""
class CanIWin {
    std::vector<std::optional<bool>> memo;
    int max = 0;

public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) {
        max = maxChoosableInteger;
        if (desiredTotal <= 0) return true;
        if (max * (max + 1) / 2 < desiredTotal) return false;
        memo = std::vector<std::optional<bool>>(1 << max);
        return wins(0, desiredTotal);
    }

private:
    bool wins(int used, int missing) {
        if (memo[used].has_value()) return *memo[used];
        bool win = false;
        for (int x = max; x > 0 && !win; --x) {
            int bit = 1 << (x - 1);
            if ((used & bit) == 0) win = x >= missing || !wins(used | bit, missing - x);
        }
        memo[used] = win;
        return win;
    }
};
""",
            trace=r"""
function run(n, t) {
  const M = {}, U = new Set(), N = [...Array(n).keys()].map(i => i + 1); let h = 0; A.step(`Reach ${t} with the numbers 1 to ${n}. The sum of all is ${n * (n + 1) / 2}.`, A.arr('numbers', N, { noIdx: true })); const V = (x, c) => A.arr('numbers', N, { noIdx: true, hl: { ...Object.fromEntries([...U].map(u => [u - 1, 'sel'])), ...(x ? { [x - 1]: c } : {}) } }); const f = (m, d) => { const k = [...U].sort((a, b) => a - b).join(' ') || 'none'; if (k in M) { h++; return M[k]; } let w = false, y = 0; for (let x = n; x && !w; x--) { if (U.has(x)) continue; if (x >= m) { w = true; y = x; } else { U.add(x); const o = f(m - x, d + 1); U.delete(x); if (!o) { w = true; y = x; } } } M[k] = w; A.step(`${d % 2 ? 'Second' : 'First'} player, ${m} missing, used: ${k}. ${w ? (y >= m ? `Taking ${y} wins at once` : `Taking ${y} leaves a lost position`) : 'Every number lets the other player win'}.`, V(y, 'ok'), A.vars({ position: w ? 'won' : 'lost', 'stored sets': Object.keys(M).length, 'found in memory': h })); return w; }; const r = f(t, 0); A.step(r ? 'The first player can force a win.' : 'The second player wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Total out of reach', 'numbers to 4, total 11', () => { A.step('Even all numbers together give only 10.', A.arr('numbers', [1, 2, 3, 4], { noIdx: true })); A.step('Sum of 1 to 4.', A.vars({ sum: 10, total: 11 })); A.step('The total can never be reached.', A.vars({ missing: 1 })); A.step('So nobody can force a win.', A.vars({ winner: 'nobody' })); A.step('No win.', A.text('Result', false, 'bad')); });
A.scenario('A forced win', 'numbers to 4, total 8', () => run(4, 8));
A.scenario('A lost start', 'numbers to 4, total 5', () => run(4, 5));
""",
        ),
    ],
)
