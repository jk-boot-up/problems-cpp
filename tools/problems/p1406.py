"""1406. Stone Game III"""

PROBLEM = dict(
    num=1406,
    slug='stone-game-iii',
    title='Stone Game III',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Stones with values (also negative ones) lie in a row. Alice and Bob take turns, Alice first; each takes 1, 2 or 3 stones from the front. Both play as well as possible. Return `"Alice"`, `"Bob"` or `"Tie"`.

**Example**
```
[1,2,3,7]  → "Bob"
[1,2,3,-9] → "Alice"
[1,2,3,6]  → "Tie"
```

**Constraints**
* `1 <= n <= 5 * 10^4`
""",
    test=r"""
static StoneGameThree solution;

TEST(examples) {
    expectEqual("Bob", solution.stoneGameIII({1, 2, 3, 7}));
    expectEqual("Alice", solution.stoneGameIII({1, 2, 3, -9}));
    expectEqual("Tie", solution.stoneGameIII({1, 2, 3, 6}));
    expectEqual("Alice", solution.stoneGameIII({1, 2, 3, -1, -2, -3, 7}));
}
""",
    versions=[
        dict(
            name='Plain recursion',
            idea='Try all three moves at every position without storing anything.',
            approach=r"""
**Game tree.** The same rule as code; equal positions are computed again and again.

* Time: **O(3^n)** — three moves per position.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class StoneGameThree {
public:
    std::string stoneGameIII(const std::vector<int>& stoneValue) {
        int lead = this->lead(stoneValue, 0);
        return lead > 0 ? "Alice" : lead < 0 ? std::string("Bob") : "Tie";
    }

private:
    int lead(const std::vector<int>& v, int i) {
        if (i == std::ssize(v)) return 0;
        int best = INT_MIN, taken = 0;
        for (int j = i; j < std::min(i + 3, static_cast<int>(v.size())); ++j) {
            taken += v[j];
            best = std::max(best, taken - lead(v, j + 1));
        }
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(v) {
  let c = 0; A.step('Try all moves from the first stone on.', A.arr('values', v)); const f = (i, d) => { if (i === v.length) return 0; c++; let b = -Infinity, y = i, t = 0; for (let j = i; j < Math.min(i + 3, v.length); j++) { t += v[j]; const x = t - f(j + 1, d + 1); if (x > b) { b = x; y = j; } } A.step(`${d % 2 ? 'Bob' : 'Alice'} at stone ${i}: best is to take ${y - i + 1}, lead ${b}.`, A.arr('values', v, { range: [i, y], hl: { [i]: 'cur' } }), A.vars({ depth: d, 'computed positions': c })); return b; }; const l = f(0, 0), r = l > 0 ? 'Alice' : l < 0 ? 'Bob' : 'Tie'; A.step(`Alice's best lead is ${l}.`, A.text('Result', r, 'ok'));
}
A.scenario('A tie', '[1,2,3,6]', () => run([1, 2, 3, 6]));
""",
        ),
        dict(
            name='Best lead from the end',
            idea='For each position, compute how far ahead the player to move can get.',
            approach=r"""
**Difference instead of two scores.** `lead(i)` is the best difference for the player who moves at stone `i`. After taking some stones, the opponent has `lead(j)`, which counts against you: `taken - lead(j)`. Only the next three values are needed.

* Time: **O(n)** — three choices per position.
* Space: **O(1)** — three values.
""",
            code=r"""
class StoneGameThree {
public:
    std::string stoneGameIII(const std::vector<int>& stoneValue) {
        std::vector<int> lead(4);  // lead[j % 4] for the next three positions
        for (int i = std::ssize(stoneValue) - 1; i >= 0; --i) {
            int best = INT_MIN, taken = 0;
            for (int j = i; j < std::min(i + 3, static_cast<int>(stoneValue.size())); ++j) {
                taken += stoneValue[j];
                int rest = j + 1 == std::ssize(stoneValue) ? 0 : lead[(j + 1) % 4];
                best = std::max(best, taken - rest);
            }
            lead[i % 4] = best;
        }
        return lead[0] > 0 ? "Alice" : lead[0] < 0 ? std::string("Bob") : "Tie";
    }
};
""",
            trace=r"""
function run(v) {
  const n = v.length, L = [...v.map(() => ''), 0]; A.step('Behind the last stone, nobody is ahead.', A.arr('values', v), A.arr('lead', L, { hl: { [n]: 'ok' } })); for (let i = n - 1; i >= 0; i--) { let b = -Infinity, y = 0, t = 0; const T = []; for (let j = i; j < Math.min(n, i + 3); j++) { t += v[j]; const x = t - L[j + 1]; T.push(`${j - i + 1}: ${t} − (${L[j + 1]}) = ${x}`); if (x > b) { b = x; y = j; } } L[i] = b; A.step(`Stone ${i}. Take ${T.join('; ')}.`, A.arr('values', v, { range: [i, y], hl: { [i]: 'cur' } }), A.arr('lead', L, { hl: { [i]: 'cur', [y + 1]: 'ok' } })); } const r = L[0] > 0 ? 'Alice' : L[0] < 0 ? 'Bob' : 'Tie'; A.step(`Alice's best lead is ${L[0]}.`, A.text('Result', r, 'ok'));
}
A.scenario('Bob wins', '[1,2,3,7]', () => run([1, 2, 3, 7]));
A.scenario('Negative stone', '[1,2,3,-9]', () => run([1, 2, 3, -9]));
""",
        ),
    ],
)
