"""8. String to Integer (atoi)"""

PROBLEM = dict(
    num=8,
    slug='string-to-integer-atoi',
    title='String to Integer (atoi)',
    diff='Medium',
    topic='Strings',
    spec=r"""
Convert a string to a 32-bit signed integer:
1. skip leading spaces; 2. read an optional `+` or `-`; 3. read digits until a non-digit (ignore the rest);
4. if no digits were read the result is 0; 5. clamp to `[-2^31, 2^31 - 1]`.

**Example**
```
"42" → 42,   "   -042" → -42,   "1337c0d3" → 1337,   "0-1" → 0,   "words and 987" → 0
```

**Constraints**
* `0 <= s.length <= 200`
""",
    test=r"""
static StringToInteger solution;

static void converts(const std::string& s, int expected) { expectEqual(expected, solution.myAtoi(s)); }

TEST(convertsTable) {
    converts("42", 42);
    converts("   -042", -42);
    converts("1337c0d3", 1337);
    converts("0-1", 0);
    converts("words and 987", 0);
    converts("-91283472332", INT_MIN);
    converts("2147483648", 2147483647);
    converts("", 0);
}
""",
    versions=[
        dict(
            name='Single pass with clamping',
            idea='Skip spaces, read an optional sign, then digits, clamping to the 32-bit range as soon as it would overflow.',
            approach=r"""
**Careful scanning.** Accumulate digits; before `result * 10 + d`, check `result > (MAX - d) / 10` and clamp according to the sign.

* Time: **O(n)** — one pass.
* Space: **O(1)** — a few variables.
""",
            code=r"""
class StringToInteger {
public:
    int myAtoi(const std::string& s) {
        int i = 0, n = std::ssize(s), sign = 1, result = 0;
        while (i < n && s[i] == ' ') ++i;
        if (i < n && (s[i] == '+' || s[i] == '-')) sign = s[i++] == '-' ? -1 : 1;
        while (i < n && std::isdigit(s[i])) {
            int d = s[i++] - '0';
            if (result > (INT_MAX - d) / 10) return sign == 1 ? INT_MAX : INT_MIN;
            result = result * 10 + d;
        }
        return sign * result;
    }
};
""",
            trace=r"""
function run(s) {
  let i = 0, sign = 1, res = 0;
  const shown = [...s].map(c => (c === ' ' ? '␣' : c));
  while (i < s.length && s[i] === ' ') i++;
  A.step(`Skip ${i} leading space${i === 1 ? '' : 's'}.`, A.arr('s', shown, { hl: Object.fromEntries([...Array(i)].map((_, t) => [t, 'dim'])) }));
  if (s[i] === '+' || s[i] === '-') { sign = s[i] === '-' ? -1 : 1; A.step(`Read the sign '${s[i]}'.`, A.arr('s', shown, { hl: { [i]: 'alt' } })); i++; }
  while (i < s.length && /[0-9]/.test(s[i])) {
    const d = +s[i];
    if (res > (2147483647 - d) / 10) { const c = sign > 0 ? 2147483647 : -2147483648; A.step(`Adding ${d} would overflow, so clamp to ${c}.`, A.arr('s', shown, { hl: { [i]: 'bad' } }), A.text('Result', c, 'ok')); return; }
    res = res * 10 + d;
    A.step(`Digit ${d}: value ${res}.`, A.arr('s', shown, { hl: { [i]: 'ok' } }), A.vars({ value: res, sign }));
    i++;
  }
  A.step(i < s.length ? `'${s[i]}' is not a digit: stop reading.` : 'End of string.', A.arr('s', shown, i < s.length ? { hl: { [i]: 'bad' } } : {}), A.text('Result', sign * res, 'ok'));
}
A.scenario('Spaces and sign', 's = "   -042"', () => run('   -042'));
A.scenario('Trailing letters', 's = "1337c0d3"', () => run('1337c0d3'));
""",
        ),
        dict(
            name='State machine',
            idea='A small table says which state follows for each kind of character.',
            approach=r"""
**Automaton.** The states are start, sign, number and end; the kinds of characters are space, sign, digit and other. The rules are data instead of nested conditions, so special cases such as `+-12` need no extra code. The value is kept as a `long long` and limited after every digit.

* Time: **O(n)** — one table lookup per character.
* Space: **O(1)** — a fixed table.
""",
            code=r"""
class StringToInteger {
    static constexpr int START = 0;
    static constexpr int SIGN = 1;
    static constexpr int NUMBER = 2;
    static constexpr int END = 3;
    inline static const std::vector<std::vector<int>> NEXT = {
        {START, SIGN, NUMBER, END}, {END, END, NUMBER, END}, {END, END, NUMBER, END}};

public:
    int myAtoi(const std::string& s) {
        int state = START, sign = 1;
        long long value = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            int kind = c == ' ' ? 0 : c == '+' || c == '-' ? 1 : c >= '0' && c <= '9' ? 2 : 3;
            state = NEXT[state][kind];
            if (state == END) break;
            if (state == SIGN && c == '-') sign = -1;
            if (state == NUMBER) value = std::min(10 * value + c - '0', sign > 0 ? INT_MAX : 1LL + INT_MAX);
        }
        return static_cast<int>(sign * value);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const N = [[0, 1, 2, 3], [3, 3, 2, 3], [3, 3, 2, 3]], W = ['start', 'sign', 'number', 'end'], K = ['space', 'sign', 'digit', 'other']; let t = 0, g = 1, v = 0; const T = [['state', ...K], ...N.map((r, i) => [W[i], ...r.map(x => W[x])])]; const V = (i, h) => [A.chars('s', s, { hl: { [i]: 'cur' } }), A.grid('next state', T, { hl: h }), A.vars({ state: W[t], sign: g, value: v })]; A.step('Begin in the state start.', V(-1, {})); for (let i = 0; i < s.length; i++) { const c = s[i], k = c === ' ' ? 0 : '+-'.includes(c) ? 1 : c >= '0' && c <= '9' ? 2 : 3, o = t; t = N[t][k]; if (t === 1 && c === '-') g = -1; if (t === 2) v = Math.min(10 * v + +c, g > 0 ? 2147483647 : 2147483648); A.step(`${c === ' ' ? 'Space' : c}: from ${W[o]} to ${W[t]}.`, V(i, { [`${o + 1},${k + 1}`]: 'ok' })); if (t === 3) break; } A.step(`${g * v || 0}.`, A.text('Result', g * v || 0, 'ok'));
}
A.scenario('Spaces and sign', '"  -042"', () => run('  -042'));
A.scenario('Letters end the number', '"1337c0d3"', () => run('1337c0d3'));
A.scenario('Two signs', '"+-12"', () => run('+-12'));
""",
        ),
    ],
)
