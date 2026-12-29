"""869. Reordered Power of 2"""

PROBLEM = dict(
    num=869,
    slug='reordered-power-of-2',
    title='Reordered Power of 2',
    diff='Medium',
    topic='Counting',
    spec=r"""
Return whether the digits of `n` can be reordered, without a leading zero, to a power of two.

**Example**
```
n = 1  → true
n = 10 → false
```

**Constraints**
* `1 <= n <= 10^9`
""",
    test=r"""
static ReorderedPowerOfTwo solution;

TEST(examples) {
    expectTrue(solution.reorderedPowerOf2(1));
    expectFalse(solution.reorderedPowerOf2(10));
    expectTrue(solution.reorderedPowerOf2(61));
    expectTrue(solution.reorderedPowerOf2(821));
    expectFalse(solution.reorderedPowerOf2(1000000000));
}
""",
    versions=[
        dict(
            name='Try all orders',
            idea='Build each permutation of the digits and test it.',
            approach=r"""
**Backtracking.** Choose an unused digit for each place, but no zero at the beginning. A number is a power of two if only one bit is set.

* Time: **O(d! · d)** — `d` is the number of digits, at most ten.
* Space: **O(d)** — recursion depth and marks.
""",
            code=r"""
class ReorderedPowerOfTwo {
public:
    bool reorderedPowerOf2(int n) {
        std::string digits = std::to_string(n);
        std::vector<bool> used(digits.size());
        return build(digits, used, 0, 0);
    }

private:
    bool build(const std::string& digits, std::vector<bool>& used, int placed, long long number) {
        if (placed == std::ssize(digits)) return (number & (number - 1)) == 0;
        for (int i = 0; i < std::ssize(digits); ++i) {
            if (used[i] || (placed == 0 && digits[i] == '0')) continue;
            used[i] = true;
            if (build(digits, used, placed + 1, 10 * number + digits[i] - '0')) return true;
            used[i] = false;
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  const D = [...String(n)], U = []; A.step(`All orders of the digits of ${n}.`, A.chars('digits', D)); const f = () => { if (U.length === D.length) { const x = +U.map(i => D[i]).join(''), o = !(x & (x - 1)); A.step(`${x} is ${o ? 'a power of two' : 'no power of two'}.`, A.chars('order', String(x), { hl: Object.fromEntries(D.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ binary: x.toString(2) })); return o; } for (let i = 0; i < D.length; i++) { if (U.includes(i) || (!U.length && D[i] === '0')) continue; U.push(i); if (f()) return true; U.pop(); } return false; }; const r = f(); A.step(r ? 'Found one.' : 'No order works.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('A match', 'n = 218', () => run(218));
A.scenario('Zero must not lead', 'n = 103', () => run(103));
""",
        ),
        dict(
            name='Compare digit counts',
            idea='A power of two can be formed exactly if it has the same digits.',
            approach=r"""
**Signature.** Reordering does not change how often each digit occurs. Only 30 powers of two are possible. Pack the counts into one number: digit `d` adds `10^d`, so each decimal place holds one count (at most 9, or 10 zeros only for `10^9`, which no power of two can match). A power of two has no leading zero.

* Time: **O(log² n)** — 30 powers with at most ten digits each.
* Space: **O(1)**
""",
            code=r"""
class ReorderedPowerOfTwo {
public:
    bool reorderedPowerOf2(int n) {
        long long wanted = signature(n);
        for (int power = 1; power > 0; power <<= 1)
            if (signature(power) == wanted) return true;
        return false;
    }

private:
    long long signature(int x) {
        long long counts = 0;
        for (; x > 0; x /= 10) counts += static_cast<long long>(std::pow(10, x % 10));
        return counts;
    }
};
""",
            trace=r"""
function run(n) {
  const S = x => [...String(x)].sort().join(''), C = x => [...Array(10).keys()].map(d => [...String(x)].filter(c => +c === d).length); A.step(`Digit counts of ${n}.`, A.chars('n', String(n)), A.arr('count', C(n))); for (let p = 1; p < 2 ** 31; p *= 2) { const o = S(p) === S(n); if (String(p).length < String(n).length) continue; if (String(p).length > String(n).length) break; A.step(`${p}: ${o ? 'the same digits' : 'other digits'}.`, A.chars('power of two', String(p), { hl: Object.fromEntries([...String(p)].map((_, i) => [i, o ? 'ok' : 'cur'])) }), A.arr('its count', C(p), { hl: Object.fromEntries(C(p).map((c, d) => [d, c === C(n)[d] ? 'ok' : 'bad'])) }), A.arr('count', C(n))); if (o) { A.step(`${n} can be reordered to ${p}.`, A.text('Result', true, 'ok')); return; } } A.step('Powers with another length cannot match.', A.vars({ digits: String(n).length })); A.step('No power of two fits.', A.text('Result', false, 'bad'));
}
A.scenario('A match', 'n = 821', () => run(821));
A.scenario('No match', 'n = 334', () => run(334));
""",
        ),
    ],
)
