"""470. Implement Rand10() Using Rand7()"""

PROBLEM = dict(
    num=470,
    slug='implement-rand10-using-rand7',
    title='Implement Rand10() Using Rand7()',
    diff='Medium',
    topic='Randomized',
    spec=r"""
`rand7()` returns each number from 1 to 7 with equal probability. Build `rand10()` from it, which returns each number from 1 to 10 with equal probability. No other source of randomness is allowed.

**Example**
```
three calls → for example 3, 8, 10
```

**Constraints**
* up to `10^5` calls
""",
    test=r"""
static Rand10FromRand7 solution;

TEST(examples) {
    std::vector<int> count(11);
    for (int i = 0; i < 100'000; ++i) ++count[solution.rand10()];
    expectEqual(0, count[0]);
    for (int v = 1; v <= 10; ++v) expectTrue(std::abs(count[v] - 10'000) < 800);
}
""",
    versions=[
        dict(
            name='Half and fifth separately',
            idea='One call decides between the lower and the upper half, another one chooses within five numbers.',
            approach=r"""
**Two small decisions.** Reject 7, then odd or even is a fair coin. Reject 6 and 7, then 1 to 5 are equally likely. For the upper half, add 5.

* Time: **O(1)** — expected: 7/6 + 7/5, about 2.57 calls of `rand7`.
* Space: **O(1)**
""",
            code=r"""
class Rand10FromRand7 {
    std::mt19937 random{std::random_device{}()};

public:
    int rand10() {
        int coin, five;
        do coin = rand7();
        while (coin == 7);
        do five = rand7();
        while (five > 5);
        return coin % 2 == 0 ? five + 5 : five;
    }

    int rand7() { return std::uniform_int_distribution<int>(0, 6)(random) + 1; }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(D) {
  let i = 0; const o = [], S = [1, 2, 3, 4, 5, 6, 7]; A.step('First a fair coin, then a number from 1 to 5.', A.arr('rand7', S, { noIdx: true })); while (i < D.length) { while (D[i] === 7) { A.step('Coin: 7 is rejected.', A.arr('rand7', S, { noIdx: true, hl: { 6: 'bad' } })); i++; } const c = D[i++]; A.step(`Coin: ${c} is ${c % 2 ? 'odd, lower half' : 'even, upper half'}.`, A.arr('rand7', S, { noIdx: true, hl: { [c - 1]: 'ok' } })); while (D[i] > 5) { A.step(`Number: ${D[i]} is rejected.`, A.arr('rand7', S, { noIdx: true, hl: { [D[i] - 1]: 'bad' } })); i++; } const f = D[i++], r = c % 2 ? f : f + 5; o.push(r); A.step(`Number ${f}${c % 2 ? '' : ' + 5'}: result ${r}.`, A.arr('rand7', S, { noIdx: true, hl: { [f - 1]: 'ok' } }), A.arr('results', o)); } A.step('Each number from 1 to 10 has the same chance.', A.arr('results', o));
}
A.scenario('With rejections', 'rand7: 7, 4, 6, 3, 1, 5', () => run([7, 4, 6, 3, 1, 5]));
""",
        ),
        dict(
            name='Two calls as one of 49',
            idea='Two calls give 49 equally likely numbers; use 40 of them and throw the rest away.',
            approach=r"""
**Rejection sampling.** `7 · (rand7() - 1) + rand7()` is uniform from 1 to 49. The first 40 values are four complete groups of ten; taken modulo 10, they are uniform. For 41 to 49, try again. Adding two calls directly would not work, because sums in the middle are more likely.

* Time: **O(1)** — expected: 49/40 rounds of 2 calls, so 2.45 calls of `rand7`.
* Space: **O(1)**
""",
            code=r"""
class Rand10FromRand7 {
    std::mt19937 random{std::random_device{}()};

public:
    int rand10() {
        int x;
        do x = 7 * (rand7() - 1) + rand7();
        while (x > 40);
        return x % 10 + 1;
    }

    int rand7() { return std::uniform_int_distribution<int>(0, 6)(random) + 1; }
};
""",
            trace=r"""
function run(D) {
  const G = [...Array(7)].map((_, r) => [...Array(7)].map((_, c) => { const x = 7 * r + c + 1; return x > 40 ? '×' : x % 10 + 1; })); A.step('Row: first call. Column: second call. Each result fills exactly 4 of the 49 cells.', A.grid('result of rand10', G)); const o = []; for (let i = 0; i < D.length; i += 2) { const [a, b] = [D[i], D[i + 1]], x = 7 * (a - 1) + b; A.step(`rand7 gives ${a} and ${b}: 7 · ${a - 1} + ${b} = ${x}.`, A.grid('result of rand10', G, { hl: { [`${a - 1},${b - 1}`]: 'cur' } })); if (x > 40) A.step(`${x} is above 40: try again.`, A.grid('result of rand10', G, { hl: { [`${a - 1},${b - 1}`]: 'bad' } })); else { o.push(x % 10 + 1); A.step(`${x} mod 10 + 1 = ${x % 10 + 1}.`, A.grid('result of rand10', G, { hl: { [`${a - 1},${b - 1}`]: 'ok' } }), A.arr('results', o)); } } A.step('Each number from 1 to 10 has the same chance.', A.arr('results', o));
}
A.scenario('Immediate hits', 'rand7: 3, 5, 1, 7', () => run([3, 5, 1, 7]));
A.scenario('Rejected once', 'rand7: 7, 2, 4, 4', () => run([7, 2, 4, 4]));
""",
        ),
    ],
)
