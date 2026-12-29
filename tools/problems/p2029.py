"""2029. Stone Game IX"""

PROBLEM = dict(
    num=2029,
    slug='stone-game-ix',
    title='Stone Game IX',
    diff='Medium',
    topic='Math',
    spec=r"""
Alice and Bob remove one stone in turn; Alice begins. Whoever makes the sum of all removed stones divisible by 3 loses. If no stones are left, Bob wins. Both play perfectly. Return whether Alice wins.

**Example**
```
[2,1]       → true
[2]         → false
[5,1,2,4,3] → false
```

**Constraints**
* up to `10^5` stones
""",
    test=r"""
static StoneGameNine solution;

TEST(examples) {
    expectTrue(solution.stoneGameIX({2, 1}));
    expectFalse(solution.stoneGameIX({2}));
    expectFalse(solution.stoneGameIX({5, 1, 2, 4, 3}));
    expectTrue(solution.stoneGameIX({1, 1, 1, 3}));
    expectFalse(solution.stoneGameIX({1, 1, 3}));
}
""",
    versions=[
        dict(
            name='Play all games',
            idea='Try every kind of stone for each position and store the winner.',
            approach=r"""
**Memoised game tree.** A position is described by the numbers of stones left for each remainder; the turn and the sum follow from them. A player wins if one safe move leads to a position that this player wins.

* Time: **O(n³)** — one position for each combination of the three counts, three moves each.
* Space: **O(n³)** — the stored winners.
""",
            code=r"""
class StoneGameNine {
    std::vector<std::vector<std::vector<std::optional<bool>>>> memo;

public:
    bool stoneGameIX(const std::vector<int>& stones) {
        std::vector<int> left(3);
        for (int s : stones) ++left[s % 3];
        memo = std::vector<std::vector<std::vector<std::optional<bool>>>>(
            left[0] + 1,
            std::vector<std::vector<std::optional<bool>>>(left[1] + 1, std::vector<std::optional<bool>>(left[2] + 1)));
        return aliceWins(left, 0, true);
    }

private:
    bool aliceWins(std::vector<int>& left, int sum, bool aliceMoves) {
        if (left[0] + left[1] + left[2] == 0) return false;
        std::optional<bool> known = memo[left[0]][left[1]][left[2]];
        if (known.has_value()) return *known;
        bool winner = !aliceMoves;  // without a good move, the other player wins
        for (int kind = 0; kind < 3; ++kind) {
            if (left[kind] == 0 || (sum + kind) % 3 == 0) continue;
            --left[kind];
            if (aliceWins(left, (sum + kind) % 3, !aliceMoves) == aliceMoves) winner = aliceMoves;
            ++left[kind];
        }
        memo[left[0]][left[1]][left[2]] = winner;
        return winner;
    }
};
""",
            tc='n3',
            sc='n3',
            trace=r"""
function run(a) {
  const L = [0, 0, 0], M = {}; a.forEach(x => L[x % 3]++); const N = t => (t ? 'Alice' : 'Bob'); A.step('Count the stones by remainder.', A.arr('stones', a), A.arr('left', L)); const f = (s, t) => { const k = L.join(' '); if (L.every(x => !x)) { A.step('No stones are left: Bob wins.', A.arr('left', L), A.map('winner by stones left', M)); return false; } if (k in M) { A.step(`Position ${k} is known: ${M[k]} wins.`, A.arr('left', L), A.map('winner by stones left', M, { hl: k })); return M[k] === 'Alice'; } let w = !t, any = false; for (let c = 0; c < 3; c++) { if (!L[c] || (s + c) % 3 === 0) continue; any = true; A.step(`${N(t)} takes a stone with remainder ${c}: the sum has the remainder ${(s + c) % 3}.`, A.arr('left', L, { hl: { [c]: 'cur' } }), A.map('winner by stones left', M)); L[c]--; if (f((s + c) % 3, !t) === t) w = t; L[c]++; } M[k] = N(w); A.step(any ? `${N(t)} to move with ${k}: ${N(w)} wins.` : `${N(t)} has no safe move with ${k}: ${N(w)} wins.`, A.arr('left', L, { hl: { 0: w ? 'ok' : 'bad', 1: w ? 'ok' : 'bad', 2: w ? 'ok' : 'bad' } }), A.map('winner by stones left', M, { hl: k })); return w; }; const r = f(0, true); A.step(r ? 'Alice wins.' : 'Bob wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('One stone of each kind', '[3,1,2]', () => run([3, 1, 2]));
A.scenario('Both kinds exist', '[2,1,4]', () => run([2, 1, 4]));
""",
        ),
        dict(
            name='Only the remainders count',
            idea='After the first stone, the safe moves are forced; count the stones by remainder and decide directly.',
            approach=r"""
**Forced sequence.** Only the remainders by 3 matter. Without zeros, the game after a first 1 must go `1, 1, 2, 1, 2, …`, and after a first 2 `2, 2, 1, 2, 1, …`. A stone with remainder 0 only passes the turn to the other player.
**Even number of zeros.** They cancel out. Alice begins with the rarer kind and wins if both kinds exist.
**Odd number of zeros.** The roles are swapped once. Alice needs one kind to be more than 2 stones ahead.

* Time: **O(n)** — counting.
* Space: **O(1)** — three counters.
""",
            code=r"""
class StoneGameNine {
public:
    bool stoneGameIX(const std::vector<int>& stones) {
        std::vector<int> count(3);
        for (int s : stones) ++count[s % 3];
        if (count[0] % 2 == 0) return count[1] > 0 && count[2] > 0;
        return std::abs(count[1] - count[2]) > 2;
    }
};
""",
            trace=r"""
function run(a) {
  const C = [0, 0, 0]; A.step('Only the remainder by 3 matters.', A.arr('stones', a), A.arr('remainder', a.map(x => x % 3))); a.forEach((x, i) => { C[x % 3]++; A.step(`${x} has the remainder ${x % 3}.`, A.arr('stones', a, { hl: { [i]: 'cur' } }), A.arr('count by remainder', C, { hl: { [x % 3]: 'ok' } })); }); const e = C[0] % 2 === 0, r = e ? C[1] > 0 && C[2] > 0 : Math.abs(C[1] - C[2]) > 2; A.step(`${C[0]} stone${C[0] === 1 ? '' : 's'} with remainder 0: ${e ? 'an even number, they cancel out' : 'an odd number, the roles are swapped'}.`, A.arr('count by remainder', C, { hl: { 0: 'cur' } })); A.step(e ? `Alice needs both other kinds: ${C[1]} and ${C[2]}.` : `Alice needs a difference above 2: |${C[1]} − ${C[2]}| = ${Math.abs(C[1] - C[2])}.`, A.arr('count by remainder', C, { hl: { 1: r ? 'ok' : 'bad', 2: r ? 'ok' : 'bad' } })); A.step(r ? 'Alice wins.' : 'Bob wins.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Odd number of zeros', '[5,1,2,4,3]', () => run([5, 1, 2, 4, 3]));
A.scenario('Both kinds exist', '[2,1,4]', () => run([2, 1, 4]));
""",
        ),
    ],
)
