"""2038. Remove Colored Pieces if Both Neighbors are the Same Color"""

PROBLEM = dict(
    num=2038,
    slug='remove-colored-pieces-if-both-neighbors-are-the-same-color',
    title='Remove Colored Pieces if Both Neighbors are the Same Color',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Pieces with the colors `A` and `B` lie in a line. Alice may only remove an `A` whose two neighbours are both `A`, Bob only a `B` between two `B`; end pieces stay. Alice begins; who cannot move loses. Return whether Alice wins.

**Example**
```
"AAABABB"     → true
"AA"          → false
"ABBBBBBBAAA" → false
```

**Constraints**
* `1 <= colors.length <= 10^5`
""",
    test=r"""
static ColoredPieces solution;

TEST(examples) {
    expectTrue(solution.winnerOfGame("AAABABB"));
    expectFalse(solution.winnerOfGame("AA"));
    expectFalse(solution.winnerOfGame("ABBBBBBBAAA"));
    expectFalse(solution.winnerOfGame("AAABBB"));
    expectTrue(solution.winnerOfGame("AAAAABBB"));
}
""",
    versions=[
        dict(
            name='Play the game',
            idea='Really remove the pieces until somebody cannot move.',
            approach=r"""
**Simulation.** Which piece a player chooses does not matter, so take the first possible one. This confirms the counting argument, but searches the line again for every move.

* Time: **O(n²)** — up to `n` moves with a search each.
* Space: **O(n)** — the current line.
""",
            code=r"""
class ColoredPieces {
public:
    bool winnerOfGame(const std::string& colors) {
        std::string line = colors;
        for (bool alice = true;; alice = !alice) {
            int at = static_cast<int>(line.find(alice ? std::string("AAA") : "BBB"));
            if (at < 0) return !alice;
            line.erase(at + 1, 1);
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  A.step('Alice begins.', A.chars('line', s)); for (let a = true; ; a = !a) { const n = a ? 'Alice' : 'Bob', i = s.indexOf(a ? 'AAA' : 'BBB'); if (i < 0) { A.step(`${n} cannot move.`, A.chars('line', s)); A.step(`${a ? 'Bob' : 'Alice'} wins.`, A.text('Result', !a, a ? 'bad' : 'ok')); return; } A.step(`${n} removes the piece at index ${i + 1}.`, A.chars('line', s, { hl: { [i + 1]: 'cur' } })); s = s.slice(0, i + 1) + s.slice(i + 2); A.step('The line closes.', A.chars('line', s)); }
}
A.scenario('Several rounds', '"AAAABBBAB"', () => run('AAAABBBAB'));
A.scenario('Bob has more moves', '"ABBBBBAAA"', () => run('ABBBBBAAA'));
""",
        ),
        dict(
            name='Count the moves of both',
            idea='No move creates or destroys a move of the opponent, so only the numbers count.',
            approach=r"""
**Independent moves.** Removing a piece from a group of equal letters leaves the group with at least two pieces, so groups never merge. A group of length `L` allows exactly `L - 2` moves, which is the number of its inner pieces. Alice begins, so she needs strictly more moves than Bob.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ColoredPieces {
public:
    bool winnerOfGame(const std::string& colors) {
        int difference = 0;
        for (int i = 1; i + 1 < std::ssize(colors); ++i) {
            char c = colors[i];
            if (c == colors[i - 1] && c == colors[i + 1]) difference += c == 'A' ? 1 : -1;
        }
        return difference > 0;
    }
};
""",
            trace=r"""
function run(s) {
  let a = 0, b = 0; A.step('Count the pieces between two equal ones.', A.chars('colors', s)); for (let i = 1; i + 1 < s.length; i++) { const o = s[i] === s[i - 1] && s[i] === s[i + 1]; if (o) s[i] === 'A' ? a++ : b++; A.step(`${s.slice(i - 1, i + 2)}: ${o ? `a move for ${s[i] === 'A' ? 'Alice' : 'Bob'}` : 'no move'}.`, A.chars('colors', s, { hl: { [i]: o ? 'ok' : 'bad', [i - 1]: 'sel', [i + 1]: 'sel' } }), A.vars({ Alice: a, Bob: b })); } A.step(`${a} against ${b}: ${a > b ? 'Alice' : 'Bob'} wins.`, A.text('Result', a > b, a > b ? 'ok' : 'bad'));
}
A.scenario('Alice wins', '"AAABABB"', () => run('AAABABB'));
A.scenario('Bob has more moves', '"ABBBBBAAA"', () => run('ABBBBBAAA'));
""",
        ),
    ],
)
