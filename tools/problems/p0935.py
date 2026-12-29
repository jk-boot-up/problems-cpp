"""935. Knight Dialer"""

PROBLEM = dict(
    num=935,
    slug='knight-dialer',
    title='Knight Dialer',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
A chess knight stands on a digit of a phone pad (rows `123`, `456`, `789`, `*0#`) and makes `n - 1` jumps, always landing on digits. Return how many different numbers of length `n` it can dial, modulo `10^9 + 7`.

**Example**
```
n = 1    → 10
n = 2    → 20
n = 3131 → 136006598
```

**Constraints**
* `1 <= n <= 5000`
""",
    test=r"""
static KnightDialer solution;

TEST(examples) {
    expectEqual(10, solution.knightDialer(1));
    expectEqual(20, solution.knightDialer(2));
    expectEqual(46, solution.knightDialer(3));
    expectEqual(104, solution.knightDialer(4));
    expectEqual(136006598, solution.knightDialer(3131));
}
""",
    versions=[
        dict(
            name='Memoized recursion',
            idea='Ask how many numbers can still be dialled from a digit with a given number of jumps left.',
            approach=r"""
**Recursion with a memo.** The count for a digit and `k` remaining jumps is the sum over all next digits with `k - 1` jumps. Without a memo the same questions come up again and again, about 2.3^n times; with it, each of the 10 · n questions is answered once.

* Time: **O(n)** — ten digits for each number of jumps.
* Space: **O(n)** — the memo and the recursion depth.
""",
            code=r"""
class KnightDialer {
    inline static const std::vector<std::vector<int>> MOVES = {{4, 6}, {6, 8},    {7, 9}, {4, 8}, {0, 3, 9},
                                                               {},     {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    std::vector<std::vector<int>> memo;

public:
    int knightDialer(int n) {
        memo = std::vector<std::vector<int>>(n, std::vector<int>(10));
        long long total = 0;
        for (int d = 0; d < 10; ++d) total += count(d, n - 1);
        return static_cast<int>(total % 1'000'000'007);
    }

private:
    int count(int d, int jumps) {
        if (jumps == 0) return 1;
        if (memo[jumps][d] > 0) return memo[jumps][d];
        long long sum = 0;
        for (int to : MOVES[d]) sum += count(to, jumps - 1);
        return memo[jumps][d] = static_cast<int>(sum % 1'000'000'007);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
const MV = [[4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9], [], [0, 1, 7], [2, 6], [1, 3], [2, 4]];
function run(n) {
  const M = [...Array(n - 1)].map(() => new Array(10).fill('')); let t = 0; const V = hl => A.grid('memo (row: jumps left minus 1, column: digit)', M, { hl }); A.step(`Dial ${n} digits: ${n - 1} jumps after the first.`, V({})); const f = (d, k) => { if (!k) return 1; if (M[k - 1][d] !== '') return M[k - 1][d]; const p = MV[d].map(x => f(x, k - 1)); M[k - 1][d] = p.reduce((a, b) => a + b, 0); A.step(p.length ? `From ${d} with ${k} jump${k > 1 ? 's' : ''} left: go to ${MV[d].join(', ')}, together ${M[k - 1][d]}.` : `From ${d} no jump is possible: 0.`, V({ [`${k - 1},${d}`]: 'cur' })); return M[k - 1][d]; }; for (let d = 0; d < 10; d++) t += f(d, n - 1); A.step(`Add up all ten starts: ${t} numbers.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', 'n = 3', () => run(3));
""",
        ),
        dict(
            name='Count per digit, step by step',
            idea="Only the last digit matters; pass the counts along the knight's moves n − 1 times.",
            approach=r"""
**Ten counters.** `ways[d]` is the number of dialled numbers that end at `d`. For one more digit, each `d` receives the counts of all digits from which it can be reached. The moves are symmetrical, so one table serves both directions.

* Time: **O(n)** — about 20 additions per jump.
* Space: **O(1)** — ten counters.
""",
            code=r"""
class KnightDialer {
    inline static const std::vector<std::vector<int>> MOVES = {{4, 6}, {6, 8},    {7, 9}, {4, 8}, {0, 3, 9},
                                                               {},     {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

public:
    int knightDialer(int n) {
        int mod = 1'000'000'007;
        std::vector<long long> ways(10, 1);
        for (int step = 1; step < n; ++step) {
            std::vector<long long> next(10);
            for (int d = 0; d < 10; ++d) {
                for (int from : MOVES[d]) next[d] += ways[from];
                next[d] %= mod;
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (long long w : ways) total += w;
        return static_cast<int>(total % mod);
    }
};
""",
            trace=r"""
const MV = [[4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9], [], [0, 1, 7], [2, 6], [1, 3], [2, 4]];
function run(n) {
  let w = new Array(10).fill(1); const pad = h => A.grid('phone pad', [[1, 2, 3], [4, 5, 6], [7, 8, 9], ['', 0, '']], { hl: h }), P = d => (d ? `${Math.floor((d - 1) / 3)},${(d - 1) % 3}` : '3,1'); A.step('Length 1: one number per digit.', pad({}), A.arr('numbers ending at each digit', w)); A.step('For example, 4 can be reached from 0, 3 and 9.', pad({ [P(4)]: 'cur', [P(0)]: 'ok', [P(3)]: 'ok', [P(9)]: 'ok' }), A.arr('numbers ending at each digit', w)); for (let s = 2; s <= n; s++) { w = MV.map(m => m.reduce((t, f) => t + w[f], 0)); A.step(`Length ${s}: add up the counts of the digits a jump away.${s === 2 ? ' Nothing reaches 5.' : ''}`, pad({}), A.arr('numbers ending at each digit', w), A.vars({ total: w.reduce((a, b) => a + b) })); } const t = w.reduce((a, b) => a + b); A.step(`${t} numbers.`, A.text('Result', t, 'ok'));
}
A.scenario('Four digits', 'n = 4', () => run(4));
A.scenario('Six digits', 'n = 6', () => run(6));
""",
        ),
    ],
)
