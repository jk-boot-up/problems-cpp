"""2264. Largest 3-Same-Digit Number in String"""

PROBLEM = dict(
    num=2264,
    slug='largest-3-same-digit-number-in-string',
    title='Largest 3-Same-Digit Number in String',
    diff='Easy',
    topic='Strings',
    spec=r"""
A good integer is a substring of three equal digits. Return the largest one as a string, or `""`.

**Example**
```
"6777133339" → "777"
"2300019"    → "000"
"42352338"   → ""
```

**Constraints**
* `3 <= num.length <= 1000`
""",
    test=r"""
static LargestGoodInteger solution;

TEST(examples) {
    expectEqual("777", solution.largestGoodInteger("6777133339"));
    expectEqual("000", solution.largestGoodInteger("2300019"));
    expectEqual("", solution.largestGoodInteger("42352338"));
}
""",
    versions=[
        dict(
            name='Try 999 down to 000',
            idea='Search the ten possible answers in falling order.',
            approach=r"""
**Few candidates.** Only ten strings are possible. The first one contained in `num` is the answer.

* Time: **O(n)** — at most ten searches.
* Space: **O(1)**
""",
            code=r"""
class LargestGoodInteger {
public:
    std::string largestGoodInteger(const std::string& num) {
        for (int d = 9; d >= 0; --d) {
            std::string good = repeat(std::to_string(d), 3);
            if (num.find(good) != std::string::npos) return good;
        }
        return "";
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  A.step('Start with the largest possible answer.', A.chars('num', s)); for (let d = 9; d >= 0; d--) { const g = String(d).repeat(3), i = s.indexOf(g); A.step(`${g} ${i < 0 ? 'does not occur' : `occurs at index ${i}`}.`, A.chars('num', s, { hl: i < 0 ? {} : { [i]: 'ok', [i + 1]: 'ok', [i + 2]: 'ok' } })); if (i >= 0) { A.step(`Largest: ${g}.`, A.text('Result', g, 'ok')); return; } } A.step('There is no good integer.', A.text('Result', '""', 'bad'));
}
A.scenario('Two candidates', '"6777133339"', () => run('6777133339'));
""",
        ),
        dict(
            name='Compare with the two before',
            idea='Three equal neighbours are found with one comparison at each position.',
            approach=r"""
**One pass.** At each position from 2 on, compare the digit with the two before it and remember the largest digit that occurs three times in a row.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class LargestGoodInteger {
public:
    std::string largestGoodInteger(const std::string& num) {
        int best = -1;
        for (int i = 2; i < std::ssize(num); ++i) {
            char c = num[i];
            if (c == num[i - 1] && c == num[i - 2]) best = std::max(best, c - '0');
        }
        return best < 0 ? "" : repeat(std::to_string(best), 3);
    }
};
""",
            trace=r"""
function run(s) {
  let b = -1; A.step('Look at three neighbours at a time.', A.chars('num', s)); for (let i = 2; i < s.length; i++) { const o = s[i] === s[i - 1] && s[i] === s[i - 2], c = o ? 'ok' : 'cur'; if (o) b = Math.max(b, +s[i]); A.step(`${s.slice(i - 2, i + 1)}: ${o ? 'three equal digits' : 'not all equal'}.`, A.chars('num', s, { hl: { [i - 2]: c, [i - 1]: c, [i]: c } }), A.vars({ best: b < 0 ? '–' : b })); } A.step(b < 0 ? 'There is no good integer.' : `Largest: ${String(b).repeat(3)}.`, A.text('Result', b < 0 ? '""' : String(b).repeat(3), b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two candidates', '"6777133339"', () => run('6777133339'));
A.scenario('No candidate', '"42352338"', () => run('42352338'));
""",
        ),
    ],
)
