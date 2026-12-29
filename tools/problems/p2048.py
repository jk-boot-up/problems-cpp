"""2048. Next Greater Numerically Balanced Number"""

PROBLEM = dict(
    num=2048,
    slug='next-greater-numerically-balanced-number',
    title='Next Greater Numerically Balanced Number',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
A number is balanced if every digit `d` in it occurs exactly `d` times. Return the smallest balanced number greater than `n`.

**Example**
```
1    → 22
1000 → 1333
3000 → 3133
```

**Constraints**
* `0 <= n <= 10^6`
""",
    test=r"""
static BalancedNumber solution;

TEST(examples) {
    expectEqual(22, solution.nextBeautifulNumber(1));
    expectEqual(1333, solution.nextBeautifulNumber(1000));
    expectEqual(3133, solution.nextBeautifulNumber(3000));
    expectEqual(1, solution.nextBeautifulNumber(0));
    expectEqual(1224444, solution.nextBeautifulNumber(1000000));
    expectEqual(122, solution.nextBeautifulNumber(22));
}
""",
    versions=[
        dict(
            name='Test number after number',
            idea='Go up from n + 1 and count the digits.',
            approach=r"""
**Brute force.** The largest gap up to one million is about 560 000 numbers (after 666666), which is still fast.

* Time: **O(g · log n)** — `g` is the distance to the next balanced number.
* Space: **O(log n)** — the counters and the number as digits.
""",
            code=r"""
class BalancedNumber {
public:
    int nextBeautifulNumber(int n) {
        int x = n + 1;
        while (!isBalanced(x)) ++x;
        return x;
    }

private:
    bool isBalanced(int x) {
        std::vector<int> count(10);
        for (int rest = x; rest > 0; rest /= 10) ++count[rest % 10];
        if (count[0] > 0) return false;
        for (int d = 1; d < 10; ++d)
            if (count[d] > 0 && count[d] != d) return false;
        return true;
    }
};
""",
            tc='n',
            sc='logn',
            trace=r"""
function run(n) {
  A.step(`Go up from ${n + 1}.`, A.vars({ n })); for (let x = n + 1; ; x++) { const s = String(x), b = [...s].findIndex(c => [...s].filter(y => y === c).length !== +c); A.step(b < 0 ? `${x}: every digit occurs as often as its value.` : `${x}: the digit ${s[b]} occurs ${[...s].filter(y => y === s[b]).length} time${[...s].filter(y => y === s[b]).length === 1 ? '' : 's'}.`, A.chars('number', s, { hl: b < 0 ? Object.fromEntries([...s].map((_, i) => [i, 'ok'])) : { [b]: 'bad' } })); if (b < 0) { A.step(`Next balanced number: ${x}.`, A.text('Result', x, 'ok')); return; } } }
A.scenario('Few steps', 'n = 3125', () => run(3125));
A.scenario('Two digits', 'n = 10', () => run(10));
""",
        ),
        dict(
            name='Build only balanced numbers',
            idea='Choose digits from left to right and give up when the missing copies do not fit any more.',
            approach=r"""
**Search with pruning.** For each length, beginning with that of `n`, try the digits in rising order. Every digit used needs a certain number of further copies; if they exceed the free places, stop. The numbers arise in rising order, so the first one above `n` is the answer.

* Time: **O(1)** — for up to 7 digits there are only a few hundred balanced numbers.
* Space: **O(1)** — ten counters and at most 7 levels.
""",
            code=r"""
class BalancedNumber {
    std::vector<int> count = std::vector<int>(10);
    int limit = 0;

public:
    int nextBeautifulNumber(int n) {
        limit = n;
        for (int length = std::ssize(std::to_string(n));; ++length) {
            int found = build(0, length);
            if (found > 0) return found;
        }
    }

private:
    int build(int number, int left) {
        int missing = 0;
        for (int d = 1; d < 10; ++d) {
            if (count[d] > d) return 0;
            if (count[d] > 0) missing += d - count[d];
        }
        if (missing > left) return 0;
        if (left == 0) return number > limit ? number : 0;
        int found = 0;
        for (int d = 1; d < 10 && found == 0; ++d) {
            ++count[d];
            found = build(10 * number + d, left - 1);
            --count[d];
        }
        return found;
    }
};
""",
            trace=r"""
function run(n) {
  const C = new Array(10).fill(0); A.step(`Look for a balanced number above ${n}.`, A.vars({ n })); const f = (s, l) => { let m = 0; for (let d = 1; d < 10; d++) { if (C[d] > d) return 0; if (C[d]) m += d - C[d]; } if (m > l) return 0; if (!l) { const o = +s > n; A.step(`${s} is balanced${o ? ` and above ${n}` : `, but not above ${n}`}.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, o ? 'ok' : 'bad'])) })); return o ? +s : 0; } if (s) A.step(`Prefix ${s}: ${m} more cop${m === 1 ? 'y' : 'ies'} needed, ${l} place${l > 1 ? 's' : ''} free.`, A.chars('number', s + '_'.repeat(l), { hl: { [s.length - 1]: 'cur' } }), A.arr('count', C)); for (let d = 1; d < 10; d++) { C[d]++; const r = f(s + d, l - 1); C[d]--; if (r) return r; } return 0; }; for (let L = String(n).length; ; L++) { A.step(`Numbers with ${L} digit${L > 1 ? 's' : ''}.`, A.arr('count', C)); const r = f('', L); if (r) { A.step(`Next balanced number: ${r}.`, A.text('Result', r, 'ok')); return; } } }
A.scenario('Four digits', 'n = 3000', () => run(3000));
A.scenario('One digit more', 'n = 333', () => run(333));
""",
        ),
    ],
)
