"""402. Remove K Digits"""

PROBLEM = dict(
    num=402,
    slug='remove-k-digits',
    title='Remove K Digits',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
Given a non-negative integer as a string `num` and an integer `k`, remove `k` digits so the remaining number is as small as possible.
Return it without leading zeros (`"0"` if nothing is left).

**Example**
```
num = "1432219", k = 3 → "1219"
num = "10200",   k = 1 → "200"
num = "10",      k = 2 → "0"
```

**Constraints**
* `1 <= k <= num.length <= 10^5`; `num` has no leading zeros except `"0"` itself
""",
    test=r"""
static RemoveKDigits solution;

static void smallest(const std::string& num, int k, const std::string& expected) {
    expectEqual(expected, solution.removeKdigits(num, k));
}

TEST(smallestTable) {
    smallest("1432219", 3, "1219");
    smallest("10200", 1, "200");
    smallest("10", 2, "0");
    smallest("112", 1, "11");
    smallest("9", 1, "0");
    smallest("123456", 3, "123");
    smallest("100", 1, "0");
    smallest("5337", 2, "33");
}
""",
    versions=[
        dict(
            name='Remove one digit at a time',
            idea='Delete the first digit that is larger than its right neighbour, k times.',
            approach=r"""
**Greedy rule, repeated.** With equal length, the front digits matter most. The number gets smallest if the first digit with a smaller successor disappears; without one, remove the last digit. Each round searches from the beginning.

* Time: **O(k · n)** — one search and one deletion per round.
* Space: **O(n)** — the digits.
""",
            code=r"""
class RemoveKDigits {
public:
    std::string removeKdigits(const std::string& num, int k) {
        std::string digits = num;
        for (int round = 0; round < k; ++round) {
            int i = 0;
            while (i + 1 < std::ssize(digits) && digits[i] <= digits[i + 1]) ++i;
            digits.erase(i, 1);
        }
        int zeros = 0;
        while (zeros < std::ssize(digits) - 1 && digits[zeros] == '0') ++zeros;
        return digits.empty() ? "0" : digits.substr(zeros);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, k) {
  let d = [...s]; A.step(`Remove ${k} digit${k > 1 ? 's' : ''}.`, A.chars('num', d)); for (let r = 1; r <= k; r++) { let i = 0; while (i + 1 < d.length && d[i] <= d[i + 1]) i++; A.step(i + 1 < d.length ? `Round ${r}: ${d[i]} is larger than ${d[i + 1]}, remove it.` : `Round ${r}: no digit is larger than the next one, remove the last.`, A.chars('num', d, { hl: { [i]: 'bad', [i + 1]: 'cur' } })); d.splice(i, 1); A.step('Rest.', A.chars('num', d.length ? d : ' ')); } const t = d.join('').replace(/^0+/, '') || '0'; A.step(t === d.join('') ? 'There is no leading zero.' : 'Remove leading zeros.', A.chars('num', t)); A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three digits', '"1432219", k = 3', () => run('1432219', 3));
A.scenario('Leading zeros', '"10200", k = 1', () => run('10200', 1));
""",
        ),
        dict(
            name='Monotonic increasing stack',
            idea='Scan left to right; whenever a digit is smaller than the one before it, removing the bigger one earlier helps most.',
            approach=r"""
**Greedy with a stack.** A smaller digit should move as far left as possible. Push digits onto a stack; before pushing `d`, pop larger
digits while removals remain. Leftover removals come off the end (the stack is then non-decreasing, so the tail is the largest). Finally
strip leading zeros.

* Time: **O(n)** — each digit is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class RemoveKDigits {
public:
    std::string removeKdigits(const std::string& num, int k) {
        std::string stack;
        for (char d : num) {
            while (k > 0 && std::ssize(stack) > 0 && stack.back() > d) {
                stack.pop_back();
                --k;
            }
            stack += d;
        }
        stack.resize(std::ssize(stack) - k);
        int start = 0;
        while (start < std::ssize(stack) - 1 && stack[start] == '0') ++start;
        return std::ssize(stack) == 0 ? "0" : stack.substr(start);
    }
};
""",
            trace=r"""
function run(num, k) {
  const st = [];
  A.step(`Remove ${k} digits. Keep a stack of digits; a smaller digit kicks out bigger digits before it while removals remain.`, A.chars('num', num), A.stack('kept', st), A.vars({ k }));
  for (let i = 0; i < num.length; i++) {
    const d = num[i], popped = [];
    while (k > 0 && st.length && st[st.length - 1] > d) { popped.push(st.pop()); k--; }
    st.push(d);
    A.step(popped.length ? `${d} is smaller than ${popped.join(', ')}: remove ${popped.length === 1 ? 'it' : 'them'}, then keep ${d}.` : `Keep ${d}.`, A.chars('num', num, { hl: { [i]: popped.length ? 'bad' : 'cur' } }), A.stack('kept', st), A.vars({ 'removals left': k }));
  }
  if (k) { st.length -= k; A.step(`${k} removal${k > 1 ? 's' : ''} left: drop from the end, where the largest digits are.`, A.stack('kept', st)); }
  const res = st.join('').replace(/^0+(?=.)/, '') || '0';
  A.step(`Strip leading zeros: "${res}".`, A.text('Result', res, 'ok'));
}
A.scenario('Classic', '"1432219", k = 3', () => run('1432219', 3));
A.scenario('Leading zeros', '"10200", k = 1', () => run('10200', 1));
""",
        ),
    ],
)
