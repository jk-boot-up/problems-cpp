"""1758. Minimum Changes To Make Alternating Binary String"""

PROBLEM = dict(
    num=1758,
    slug='minimum-changes-to-make-alternating-binary-string',
    title='Minimum Changes To Make Alternating Binary String',
    diff='Easy',
    topic='Strings',
    spec=r"""
One operation changes a `0` to `1` or vice versa. Return the smallest number of operations so that no two neighbours are equal.

**Example**
```
"0100" → 1
"10"   → 0
"1111" → 2
```

**Constraints**
* `1 <= s.length <= 10^4`
""",
    test=r"""
static AlternatingBinaryString solution;

TEST(examples) {
    expectEqual(1, solution.minOperations("0100"));
    expectEqual(0, solution.minOperations("10"));
    expectEqual(2, solution.minOperations("1111"));
}
""",
    versions=[
        dict(
            name='DP over the last digit',
            idea='Keep the cost of a valid prefix for each possible last digit.',
            approach=r"""
**General method.** `zero` is the lowest cost so far if the last digit is 0, `one` if it is 1. For the next digit, 0 can only follow 1 and vice versa. This also works when the changes have different costs.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.
""",
            code=r"""
class AlternatingBinaryString {
public:
    int minOperations(const std::string& s) {
        int zero = 0, one = 0;
        for (char c : s) {
            int nextZero = one + (c == '0' ? 0 : 1), nextOne = zero + (c == '1' ? 0 : 1);
            zero = nextZero;
            one = nextOne;
        }
        return std::min(zero, one);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  let z = 0, o = 0; const Z = [], O = []; A.step('Cost of an alternating prefix by its last digit.', A.chars('s', s)); [...s].forEach((c, i) => { const a = o + (c === '0' ? 0 : 1), b = z + (c === '1' ? 0 : 1), t = `Ends with 0: ${o} + ${c === '0' ? 0 : 1} = ${a}. Ends with 1: ${z} + ${c === '1' ? 0 : 1} = ${b}.`; z = a; o = b; Z.push(z); O.push(o); A.step(t, A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('last digit 0', Z, { hl: { [i]: 'ok' } }), A.arr('last digit 1', O, { hl: { [i]: 'ok' } })); }); A.step(`min(${z}, ${o}) = ${Math.min(z, o)}.`, A.text('Result', Math.min(z, o), 'ok'));
}
A.scenario('Second pattern is closer', '"110010"', () => run('110010'));
""",
        ),
        dict(
            name='Count differences to one pattern',
            idea='A position that is wrong for one pattern is right for the other.',
            approach=r"""
**Two possible targets.** The result is `0101…` or `1010…`. Count the positions that differ from the first pattern. For the second pattern, exactly the other positions differ: `n - count`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class AlternatingBinaryString {
public:
    int minOperations(const std::string& s) {
        int wrong = 0;
        for (int i = 0; i < std::ssize(s); ++i)
            if (s[i] - '0' != i % 2) ++wrong;
        return std::min(wrong, static_cast<int>(s.size()) - wrong);
    }
};
""",
            trace=r"""
function run(s) {
  let w = 0; const h = {}, p = [...s].map((_, i) => i % 2).join(''); A.step('Compare with the pattern 0101…', A.chars('s', s), A.chars('pattern', p)); [...s].forEach((c, i) => { const b = +c !== i % 2; if (b) w++; h[i] = b ? 'bad' : 'ok'; A.step(`Position ${i}: ${b ? 'different' : 'equal'}.`, A.chars('s', s, { hl: h }), A.chars('pattern', p, { hl: { [i]: 'cur' } }), A.vars({ different: w })); }); const r = Math.min(w, s.length - w); A.step(`${w} changes for 0101…, ${s.length} − ${w} = ${s.length - w} for 1010….`, A.vars({ 'for 0101…': w, 'for 1010…': s.length - w })); A.step(`${r} operation${r === 1 ? '' : 's'}.`, A.text('Result', r, 'ok'));
}
A.scenario('One change', '"0100"', () => run('0100'));
A.scenario('Second pattern is closer', '"110010"', () => run('110010'));
""",
        ),
    ],
)
