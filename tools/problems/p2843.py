"""2843. Count Symmetric Integers"""

PROBLEM = dict(
    num=2843,
    slug='count-symmetric-integers',
    title='Count Symmetric Integers',
    diff='Easy',
    topic='Math',
    spec=r"""
A number with `2n` digits is symmetric if the sum of its first `n` digits equals the sum of its last `n` digits. Return how many symmetric numbers lie in `[low, high]`.

**Example**
```
1 to 100     → 9   (11, 22, …, 99)
1200 to 1230 → 4   (1203, 1212, 1221, 1230)
```

**Constraints**
* `1 <= low <= high <= 10^4`
""",
    test=r"""
static SymmetricIntegers solution;

TEST(examples) {
    expectEqual(9, solution.countSymmetricIntegers(1, 100));
    expectEqual(4, solution.countSymmetricIntegers(1200, 1230));
    expectEqual(624, solution.countSymmetricIntegers(1, 10000));
    expectEqual(493, solution.countSymmetricIntegers(56, 7788));
}
""",
    versions=[
        dict(
            name='Test every number',
            idea='Split each number of the range into its halves.',
            approach=r"""
**Brute force.** Numbers with one, three or five digits are skipped.

* Time: **O(V)** — constant work for each of up to `10^4` numbers.
* Space: **O(1)**
""",
            code=r"""
class SymmetricIntegers {
public:
    int countSymmetricIntegers(int low, int high) {
        int total = 0;
        for (int x = low; x <= high; ++x) {
            if (x >= 10 && x < 100 && x / 10 == x % 10) ++total;
            if (x >= 1000 && x < 10000 && x / 1000 + x / 100 % 10 == x / 10 % 10 + x % 10) ++total;
        }
        return total;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(lo, hi) {
  let t = 0; A.step(`Test all numbers from ${lo} to ${hi}.`, A.vars({ total: 0 })); for (let x = lo; x <= hi; x++) { const s = String(x), h = s.length / 2; if (s.length % 2) { A.step(`${x} has an odd number of digits.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, 'bad'])) }), A.vars({ total: t })); continue; } const f = p => [...p].reduce((a, c) => a + +c, 0), a = f(s.slice(0, h)), b = f(s.slice(h)), o = a === b; if (o) t++; A.step(`${x}: ${a} and ${b}${o ? ', symmetric' : ''}.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, o ? 'ok' : i < h ? 'cur' : 'alt'])) }), A.vars({ total: t })); } A.step(`${t} symmetric number${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Four digits', '1200 to 1230', () => run(1200, 1230));
""",
        ),
        dict(
            name='Count up to a limit',
            idea='Count all symmetric numbers up to a limit by their left half, and subtract two such counts.',
            approach=r"""
**Difference of two counts.** With two digits, the symmetric numbers are the multiples of 11. With four digits, take the left half: for its digit sum `s`, there are `s + 1` fitting right halves if `s <= 9`, otherwise `19 - s`. Only for the last left half, the right halves must be tested one by one.

* Time: **O(√V)** — `V` is `high`; at most 90 left halves and 100 right halves.
* Space: **O(1)**
""",
            code=r"""
class SymmetricIntegers {
public:
    int countSymmetricIntegers(int low, int high) { return upTo(high) - upTo(low - 1); }

private:
    int upTo(int x) {
        int total = std::min(x, 99) / 11, left = x / 100;
        for (int half = 10; half < std::min(left, 100); ++half) {
            int s = digitSum(half);
            total += s <= 9 ? s + 1 : 19 - s;
        }
        if (left >= 10 && left < 100)
            for (int right = 0; right <= x % 100; ++right)
                if (digitSum(right) == digitSum(left)) ++total;
        return total;
    }

    int digitSum(int half) { return half / 10 + half % 10; }
};
""",
            trace=r"""
function run(lo, hi) {
  const S = h => Math.floor(h / 10) + h % 10; const U = x => { let t = Math.floor(Math.min(x, 99) / 11); const l = Math.floor(x / 100); A.step(`Up to ${x}: ${t} number${t === 1 ? '' : 's'} with two digits.`, A.arr('two digits', [...Array(t).keys()].map(i => 11 * (i + 1)), { noIdx: true }), A.vars({ total: t })); for (let h = 10; h < Math.min(l, 100); h++) { const s = S(h), w = s <= 9 ? s + 1 : 19 - s; t += w; A.step(`Left half ${h} has the digit sum ${s}: ${w} right halves.`, A.arr('numbers', [...Array(100).keys()].filter(r => S(r) === s).map(r => h * 100 + r), { noIdx: true }), A.vars({ total: t })); } if (l >= 10 && l < 100) { const R = [...Array(x % 100 + 1).keys()].filter(r => S(r) === S(l)); t += R.length; A.step(`Left half ${l}, right halves only up to ${x % 100}: ${R.length} fit${R.length === 1 ? 's' : ''}.`, A.arr('numbers', R.map(r => l * 100 + r), { noIdx: true }), A.vars({ total: t })); } return t; }; A.step(`Count up to ${hi} and up to ${lo - 1}.`, A.vars({ low: lo, high: hi })); const a = U(hi), b = U(lo - 1); A.step(`${a} − ${b} = ${a - b}.`, A.vars({ 'up to high': a, 'below low': b })); A.step(`${a - b} symmetric numbers.`, A.text('Result', a - b, 'ok'));
}
A.scenario('Four digits', '1200 to 1230', () => run(1200, 1230));
A.scenario('Two digits', '30 to 100', () => run(30, 100));
""",
        ),
    ],
)
