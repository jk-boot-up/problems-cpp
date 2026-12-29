"""65. Valid Number"""

PROBLEM = dict(
    num=65,
    slug='valid-number',
    title='Valid Number',
    diff='Hard',
    topic='Strings',
    spec=r"""
Return `true` if `s` is a valid number: an integer or decimal (optional sign, digits with at most one dot and at least one digit), optionally
followed by `e`/`E` and an integer exponent (optional sign, at least one digit).

**Example**
```
valid:   "2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3", "3e+7", "53.5e93"
invalid: "abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53", "."
```

**Constraints**
* `1 <= s.length <= 20`
""",
    test=r"""
static ValidNumber solution;

static void valid(const std::string& s) { expectTrue(solution.isNumber(s)); }

TEST(validTable) {
    valid("2");
    valid("0089");
    valid("-0.1");
    valid("+3.14");
    valid("4.");
    valid("-.9");
    valid("2e10");
    valid("-90E3");
    valid("3e+7");
    valid("53.5e93");
}

static void invalid(const std::string& s) { expectFalse(solution.isNumber(s)); }

TEST(invalidTable) {
    invalid("abc");
    invalid("1a");
    invalid("1e");
    invalid("e3");
    invalid("99e2.5");
    invalid("--6");
    invalid("-+3");
    invalid("95a54e53");
    invalid(".");
}
""",
    versions=[
        dict(
            name='Single scan with flags',
            idea='One pass tracking what has been seen (digits, a dot, an exponent) and rejecting anything out of place.',
            approach=r"""
**Flags.** Scan once with `digits`, `dot` and `exp` flags. A sign is allowed only at the start or right after `e`. A dot is allowed once
and never after `e`. `e` needs digits before it and resets `digits` so that digits must follow. Anything else is invalid. Valid iff
`digits` at the end.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three flags.
""",
            code=r"""
class ValidNumber {
public:
    bool isNumber(const std::string& s) {
        bool digits = false, dot = false, exp = false;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (std::isdigit(c)) {
                digits = true;
            } else if (c == '+' || c == '-') {
                if (i > 0 && s[i - 1] != 'e' && s[i - 1] != 'E') return false;
            } else if (c == '.') {
                if (dot || exp) return false;
                dot = true;
            } else if (c == 'e' || c == 'E') {
                if (exp || !digits) return false;
                exp = true;
                digits = false;
            } else {
                return false;
            }
        }
        return digits;
    }
};
""",
            trace=r"""
function run(s) {
  let digits = false, dot = false, exp = false;
  const view = (msg, i, c) => A.step(msg, A.chars('s', s, { hl: { [i]: c } }), A.vars({ digits, dot, exp }));
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (/\d/.test(c)) { digits = true; view(`'${c}' is a digit.`, i, 'ok'); }
    else if (c === '+' || c === '-') { if (i > 0 && !/[eE]/.test(s[i - 1])) { view(`A sign is only allowed at the start or right after e.`, i, 'bad'); A.step('Invalid.', A.text('Result', 'false', 'bad')); return; } view(`'${c}' is a sign in a valid place.`, i, 'sel'); }
    else if (c === '.') { if (dot || exp) { view(`A second dot, or a dot in the exponent, is not allowed.`, i, 'bad'); A.step('Invalid.', A.text('Result', 'false', 'bad')); return; } dot = true; view('The decimal point.', i, 'sel'); }
    else if (/[eE]/.test(c)) { if (exp || !digits) { view(`'${c}' needs digits before it and may appear only once.`, i, 'bad'); A.step('Invalid.', A.text('Result', 'false', 'bad')); return; } exp = true; digits = false; view('The exponent marker: digits must follow.', i, 'alt'); }
    else { view(`'${c}' cannot appear in a number.`, i, 'bad'); A.step('Invalid.', A.text('Result', 'false', 'bad')); return; }
  }
  A.step(digits ? 'The string ends with digits in the right places: valid.' : 'The string ended before the required digits.', A.text('Result', String(digits), digits ? 'ok' : 'bad'));
}
A.scenario('Valid', 's = "-12.5e+3"', () => run('-12.5e+3'));
A.scenario('Invalid', 's = "99e2.5"', () => run('99e2.5'));
""",
        ),
        dict(
            name='State machine',
            idea='A table says which state follows for each kind of character.',
            approach=r"""
**Automaton.** The states describe what has been read: nothing, a sign, digits, a point with or without digits before, digits behind the point, `e`, a sign behind `e`, digits behind `e`. A missing transition means an invalid text. At the end, the state must be one where a number may stop.

* Time: **O(n)** — one lookup per character.
* Space: **O(1)** — a table with 8 rows.
""",
            code=r"""
class ValidNumber {
    inline static const std::vector<std::vector<int>> NEXT = {{1, 2, 3, -1},   {-1, 2, 3, -1}, {-1, 2, 4, 5},
                                                              {-1, 4, -1, -1}, {-1, 4, -1, 5}, {6, 7, -1, -1},
                                                              {-1, 7, -1, -1}, {-1, 7, -1, -1}};

public:
    bool isNumber(const std::string& s) {
        int state = 0;
        for (char c : s) {
            int kind;
            if (c == '+' || c == '-') kind = 0;
            else if (c >= '0' && c <= '9') kind = 1;
            else if (c == '.') kind = 2;
            else if (c == 'e' || c == 'E') kind = 3;
            else return false;
            state = NEXT[state][kind];
            if (state < 0) return false;
        }
        return state == 2 || state == 4 || state == 7;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const N = [[1, 2, 3, -1], [-1, 2, 3, -1], [-1, 2, 4, 5], [-1, 4, -1, -1], [-1, 4, -1, 5], [6, 7, -1, -1], [-1, 7, -1, -1], [-1, 7, -1, -1]], W = ['start', 'sign', 'digits', 'point without digits', 'decimal', 'e', 'sign behind e', 'exponent'], G = [['', 'sign', 'digit', 'point', 'e'], ...N.map((r, i) => [W[i], ...r.map(x => (x < 0 ? '–' : W[x]))])]; let t = 0; A.step('Begin in the state start.', A.chars('s', s), A.grid('next state', G)); for (let i = 0; i < s.length; i++) { const c = s[i], k = '+-'.includes(c) ? 0 : c >= '0' && c <= '9' ? 1 : c === '.' ? 2 : 'eE'.includes(c) ? 3 : 4, n = k > 3 ? -1 : N[t][k]; A.step(n < 0 ? `${c} is not allowed after "${W[t]}".` : `${c}: from "${W[t]}" to "${W[n]}".`, A.chars('s', s, { hl: { [i]: n < 0 ? 'bad' : 'cur' } }), A.grid('next state', G, { hl: k > 3 ? {} : { [`${t + 1},${k + 1}`]: n < 0 ? 'bad' : 'ok' } })); if (n < 0) { A.step('Not a number.', A.text('Result', false, 'bad')); return; } t = n; } const o = [2, 4, 7].includes(t); A.step(`The text ends in "${W[t]}": ${o ? 'allowed' : 'not allowed'}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Valid', '-12.5e+3', () => run('-12.5e+3'));
A.scenario('Point behind e', '99e2.5', () => run('99e2.5'));
A.scenario('Exponent is missing', '1e', () => run('1e'));
""",
        ),
    ],
)
