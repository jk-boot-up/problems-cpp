"""1432. Max Difference You Can Get From Changing an Integer"""

PROBLEM = dict(
    num=1432,
    slug='max-difference-you-can-get-from-changing-an-integer',
    title='Max Difference You Can Get From Changing an Integer',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Choose a digit `x` and a digit `y` and replace every `x` in `num` by `y`. Do this twice independently, giving `a` and `b`; no leading zero is allowed. Return the largest `a - b`.

**Example**
```
555 → 888   (999 − 111)
9   → 8
```

**Constraints**
* `1 <= num <= 10^8`
""",
    test=r"""
static MaxDifferenceDigits solution;

TEST(examples) {
    expectEqual(888, solution.maxDiff(555));
    expectEqual(8, solution.maxDiff(9));
    expectEqual(820000, solution.maxDiff(123456));
    expectEqual(80000, solution.maxDiff(10000));
    expectEqual(8700, solution.maxDiff(9288));
}
""",
    versions=[
        dict(
            name='Try all replacements',
            idea='There are only 100 pairs of digits.',
            approach=r"""
**Brute force.** Replace `x` by `y` for all pairs, skip results with a leading zero, and keep the largest and smallest one.

* Time: **O(log num)** — 100 replacements of all digits.
* Space: **O(log num)** — the digits as text.
""",
            code=r"""
class MaxDifferenceDigits {
public:
    int maxDiff(int num) {
        std::string s = std::to_string(num);
        int high = num, low = num;
        for (char x = '0'; x <= '9'; ++x) {
            for (char y = '0'; y <= '9'; ++y) {
                std::string t = replaceAll(s, std::string(1, x), std::string(1, y));
                if (t[0] == '0') continue;
                high = std::max(high, std::stoi(t));
                low = std::min(low, std::stoi(t));
            }
        }
        return high - low;
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(n) {
  const s = String(n); let H = n, L = n; A.step('Replace each digit by all others.', A.chars('num', s)); for (const x of [...new Set(s)].sort()) { const R = [...'0123456789'].map(y => s.replaceAll(x, y)), o = R.map(t => t[0] !== '0'); R.forEach((t, i) => { if (o[i]) { H = Math.max(H, t); L = Math.min(L, t); } }); A.step(`Replace ${x} by 0 to 9.`, A.arr('results', R, { hl: Object.fromEntries(R.map((t, i) => [i, !o[i] ? 'bad' : +t === H ? 'ok' : +t === L ? 'alt' : ''])) }), A.vars({ largest: H, smallest: L })); } A.step('Replacing a digit that does not occur changes nothing.', A.vars({ largest: H, smallest: L })); A.step(`${H} − ${L} = ${H - L}.`, A.text('Result', H - L, 'ok'));
}
A.scenario('Leading 9', '9288', () => run(9288));
""",
        ),
        dict(
            name='Choose the best digit directly',
            idea='The leftmost digit that can be improved decides.',
            approach=r"""
**Largest and smallest result.** For the largest, turn the first digit that is not 9 into 9. For the smallest, turn the first digit into 1 if it is not 1 already. If it is, turn the first later digit above 1 into 0; the digit 1 itself must not become 0, because it leads the number.

* Time: **O(log num)** — a few passes over the digits.
* Space: **O(log num)** — the digits as text.
""",
            code=r"""
class MaxDifferenceDigits {
public:
    int maxDiff(int num) {
        std::string s = std::to_string(num);
        std::string high = s;
        std::string low = s;
        for (char c : s) {
            if (c == '9') continue;
            high = replaceAll(s, std::string(1, c), std::string(1, '9'));
            break;
        }
        if (s[0] != '1') low = replaceAll(s, std::string(1, s[0]), std::string(1, '1'));
        else
            for (char c : s) {
                if (c <= '1') continue;
                low = replaceAll(s, std::string(1, c), std::string(1, '0'));
                break;
            }
        return std::stoi(high) - std::stoi(low);
    }
};
""",
            trace=r"""
function run(n) {
  const s = String(n), i = [...s].findIndex(c => c !== '9'), H = i < 0 ? s : s.replaceAll(s[i], '9'); const M = (t, c) => A.chars('num', t, { hl: Object.fromEntries([...s].map((x, k) => [k, x === c ? 'ok' : ''])) }); A.step('Look for the largest and the smallest result.', A.chars('num', s)); A.step(i < 0 ? 'All digits are 9: nothing to raise.' : `Largest: the first digit that is not 9 is ${s[i]}.`, M(s, i < 0 ? '' : s[i])); A.step(`Largest result: ${H}.`, A.chars('a', H)); const f = s[0] !== '1', j = f ? 0 : [...s].findIndex(c => c > '1'), L = j < 0 ? s : s.replaceAll(s[j], f ? '1' : '0'); A.step(f ? `Smallest: the first digit ${s[0]} becomes 1.` : j < 0 ? 'Smallest: only 0 and 1 occur, nothing to lower.' : `Smallest: the first digit is 1 already, so ${s[j]} becomes 0.`, M(s, j < 0 ? '' : s[j])); A.step(`Smallest result: ${L}.`, A.chars('b', L)); A.step(`${H} − ${L} = ${H - L}.`, A.text('Result', H - L, 'ok'));
}
A.scenario('Leading 1', '123456', () => run(123456));
A.scenario('Leading 9', '9288', () => run(9288));
""",
        ),
    ],
)
