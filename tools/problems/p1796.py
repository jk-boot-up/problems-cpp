"""1796. Second Largest Digit in a String"""

PROBLEM = dict(
    num=1796,
    slug='second-largest-digit-in-a-string',
    title='Second Largest Digit in a String',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return the second largest different digit that occurs in `s`, or -1.

**Example**
```
"dfa12321afd" → 2
"abc1111"     → -1
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters and digits
""",
    test=r"""
static SecondLargestDigit solution;

TEST(examples) {
    expectEqual(2, solution.secondHighest("dfa12321afd"));
    expectEqual(-1, solution.secondHighest("abc1111"));
    expectEqual(-1, solution.secondHighest("xyz"));
    expectEqual(8, solution.secondHighest("8a9"));
    expectEqual(0, solution.secondHighest("ck077"));
}
""",
    versions=[
        dict(
            name='Mark the digits',
            idea='Mark which of the ten digits occur and read the marks from the top.',
            approach=r"""
**Ten marks.** Independent of the order in the text. The second mark from the top is the answer.

* Time: **O(n)** — one pass, plus ten marks.
* Space: **O(1)** — ten marks.
""",
            code=r"""
class SecondLargestDigit {
public:
    int secondHighest(const std::string& s) {
        std::vector<bool> seen(10);
        for (char c : s)
            if (std::isdigit(c)) seen[c - '0'] = true;
        int d = 9, found = 0;
        for (; d >= 0; --d)
            if (seen[d] && ++found == 2) break;
        return d;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const M = new Array(10).fill(''); A.step('One mark per digit.', A.chars('s', s), A.arr('seen', M)); [...s].forEach((c, i) => { if (c < '0' || c > '9' || M[c]) return; M[c] = '✓'; A.step(`Mark ${c}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('seen', M, { hl: { [c]: 'cur' } })); }); let f = 0, r = -1; for (let d = 9; d >= 0 && f < 2; d--) if (M[d]) { f++; if (f === 2) r = d; A.step(f === 1 ? `Largest digit: ${d}.` : `Next one below: ${d}.`, A.arr('seen', M, { hl: { [d]: f === 1 ? 'alt' : 'ok' } })); } A.step(r < 0 ? 'There is no second digit.' : `Second largest: ${r}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Three different digits', '"dfa12321afd"', () => run('dfa12321afd'));
A.scenario('Only one digit', '"abc1111"', () => run('abc1111'));
""",
        ),
        dict(
            name='Keep the two largest',
            idea='Update the largest and the second largest digit in one pass.',
            approach=r"""
**Two variables.** A digit above `first` pushes it down to `second`. A digit between the two replaces `second`. A digit equal to `first` must be ignored.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SecondLargestDigit {
public:
    int secondHighest(const std::string& s) {
        int first = -1, second = -1;
        for (char c : s) {
            if (!std::isdigit(c)) continue;
            int d = c - '0';
            if (d > first) {
                second = first;
                first = d;
            } else if (d < first && d > second) second = d;
        }
        return second;
    }
};
""",
            trace=r"""
function run(s) {
  let a = -1, b = -1; A.step('No digit yet.', A.chars('s', s), A.vars({ first: a, second: b })); [...s].forEach((c, i) => { if (c < '0' || c > '9') return; const d = +c; let t; if (d > a) { b = a; a = d; t = `${d} is the new largest digit.`; } else if (d < a && d > b) { b = d; t = `${d} is the new second largest.`; } else t = `${d} changes nothing.`; A.step(t, A.chars('s', s, { hl: { [i]: t.includes('new') ? 'ok' : 'cur' } }), A.vars({ first: a, second: b })); }); A.step(b < 0 ? 'There is no second digit.' : `Second largest: ${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Three different digits', '"dfa12321afd"', () => run('dfa12321afd'));
A.scenario('Only one digit', '"abc1111"', () => run('abc1111'));
""",
        ),
    ],
)
