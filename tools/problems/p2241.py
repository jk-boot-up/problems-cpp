"""2241. Design an ATM Machine"""

PROBLEM = dict(
    num=2241,
    slug='design-an-atm-machine',
    title='Design an ATM Machine',
    diff='Medium',
    topic='Design',
    spec=r"""
A machine holds notes of 20, 50, 100, 200 and 500 dollars. `deposit(banknotesCount)` adds notes in this order. `withdraw(amount)` always prefers larger notes and returns the number of notes of each kind, or `[-1]` if this does not work out; then no notes are taken.

**Example**
```
deposit([0,0,1,2,1]), withdraw(600) → [0,0,1,0,1]
deposit([0,1,0,1,1]), withdraw(600) → [-1]
withdraw(550) → [0,1,0,0,1]
```

**Constraints**
* up to `5000` calls, counts and amounts up to `10^9`
""",
    test=r"""
TEST(examples) {
    ATM atm;
    atm.deposit({0, 0, 1, 2, 1});
    expectEqual({0, 0, 1, 0, 1}, atm.withdraw(600));
    atm.deposit({0, 1, 0, 1, 1});
    expectEqual({-1}, atm.withdraw(600));
    expectEqual({0, 1, 0, 0, 1}, atm.withdraw(550));
}
""",
    versions=[
        dict(
            name='One note after the other',
            idea='Take single notes as long as they fit.',
            approach=r"""
**Simulation.** The same rule without a division. For large amounts, this takes many steps.

* Time: **O(A / 20)** — `A` is the amount; one step per note.
* Space: **O(1)** — five counters.
""",
            code=r"""
class ATM {
    inline static const std::vector<int> VALUE = {20, 50, 100, 200, 500};
    std::vector<long long> stock = std::vector<long long>(5);

public:
    void deposit(const std::vector<int>& banknotesCount) {
        for (int i = 0; i < 5; ++i) stock[i] += banknotesCount[i];
    }

    std::vector<int> withdraw(int amount) {
        std::vector<int> notes(5);
        for (int i = 4; i >= 0; --i) {
            while (amount >= VALUE[i] && stock[i] > 0) {
                amount -= VALUE[i];
                --stock[i];
                ++notes[i];
            }
        }
        if (amount == 0) return notes;
        for (int i = 0; i < 5; ++i) stock[i] += notes[i];  // put everything back
        return {-1};
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(S, a) {
  const V = [20, 50, 100, 200, 500], N = [0, 0, 0, 0, 0]; S = S.slice(); const W = i => [A.arr('value', V, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('stock', S, { noIdx: true }), A.arr('notes', N, { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ rest: a })]; A.step(`Withdraw ${a}.`, W(-1)); for (let i = 4; i >= 0; i--) { if (a < V[i] || !S[i]) A.step(a < V[i] ? `${V[i]} is more than ${a}.` : `There is no note of ${V[i]}.`, W(i)); while (a >= V[i] && S[i]) { a -= V[i]; S[i]--; N[i]++; A.step(`Take one ${V[i]}: ${a} left.`, W(i)); } } if (a) { N.forEach((c, i) => { S[i] += c; N[i] = 0; }); A.step('Something is left: put all notes back.', W(-1)); A.step('Not possible.', A.text('Result', '[-1]', 'bad')); } else A.step('The amount is complete.', A.arr('Result', N, { noIdx: true }));
}
A.scenario('Successful withdrawal', '890 dollars', () => run([2, 1, 3, 2, 1], 890));
A.scenario('Rejected', '600 dollars', () => run([0, 0, 0, 3, 1], 600));
""",
        ),
        dict(
            name='Divide by each note',
            idea='From the largest note down, take as many as needed and available.',
            approach=r"""
**Prescribed greedy.** For each note, take `min(available, amount / value)`. The machine must not try another combination: 600 with notes of 500 and three of 200 is rejected, because the 500 is taken first. Reduce the stock only after success. The counters are `long long`, since many deposits may add up.

* Time: **O(1)** — five notes per call.
* Space: **O(1)** — five counters.
""",
            code=r"""
class ATM {
    inline static const std::vector<int> VALUE = {20, 50, 100, 200, 500};
    std::vector<long long> stock = std::vector<long long>(5);

public:
    void deposit(const std::vector<int>& banknotesCount) {
        for (int i = 0; i < 5; ++i) stock[i] += banknotesCount[i];
    }

    std::vector<int> withdraw(int amount) {
        std::vector<int> notes(5);
        for (int i = 4; i >= 0; --i) {
            notes[i] = static_cast<int>(std::min<long long>(stock[i], amount / VALUE[i]));
            amount -= notes[i] * VALUE[i];
        }
        if (amount > 0) return {-1};
        for (int i = 0; i < 5; ++i) stock[i] -= notes[i];
        return notes;
    }
};
""",
            trace=r"""
function run(Q) {
  const V = [20, 50, 100, 200, 500], S = [0, 0, 0, 0, 0]; let L; A.step('The machine is empty.', A.arr('value', V, { noIdx: true }), A.arr('stock', S, { noIdx: true })); for (const q of Q) { if (Array.isArray(q)) { q.forEach((c, i) => (S[i] += c)); A.step(`Deposit ${q.map((c, i) => (c ? `${c} × ${V[i]}` : '')).filter(Boolean).join(', ')}.`, A.arr('value', V, { noIdx: true }), A.arr('stock', S, { noIdx: true, hl: Object.fromEntries(q.map((c, i) => [i, c ? 'ok' : ''])) })); continue; } let a = q; const N = [0, 0, 0, 0, 0]; for (let i = 4; i >= 0; i--) { const w = Math.floor(a / V[i]); N[i] = Math.min(S[i], w); a -= N[i] * V[i]; A.step(`Withdraw ${q}: ${w} × ${V[i]} needed, ${S[i]} available, take ${N[i]}. ${a} remain${a === 1 ? 's' : ''}.`, A.arr('value', V, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('stock', S, { noIdx: true }), A.arr('notes', N, { noIdx: true, hl: { [i]: 'ok' } }), A.vars({ rest: a })); } if (a) { L = [-1]; A.step(`${a} cannot be paid: nothing is taken.`, A.arr('stock', S, { noIdx: true }), A.arr('answer', L, { noIdx: true, hl: { 0: 'bad' } })); } else { N.forEach((c, i) => (S[i] -= c)); L = N; A.step(`Pay out ${q}.`, A.arr('stock', S, { noIdx: true }), A.arr('answer', N, { noIdx: true })); } } A.step('This is the last answer.', A.arr('Result', L, { noIdx: true }));
}
A.scenario('Successful withdrawal', '600 dollars', () => run([[0, 0, 1, 2, 1], 600]));
A.scenario('Rejected, then paid', '600 and 550 dollars', () => run([[0, 1, 0, 3, 1], 600, 550]));
""",
        ),
    ],
)
