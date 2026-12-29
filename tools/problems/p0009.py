"""9. Palindrome Number"""

PROBLEM = dict(
    num=9,
    slug='palindrome-number',
    title='Palindrome Number',
    diff='Easy',
    topic='Math',
    spec=r"""
Return `true` if the integer `x` reads the same forward and backward.

**Example**
```
121 → true,   -121 → false (reads 121-),   10 → false
```

**Constraints**
* `-2^31 <= x <= 2^31 - 1`

**Follow-up:** solve it without converting to a string.
""",
    test=r"""
static PalindromeNumber solution;

static void checks(int x, bool expected) { expectEqual(expected, solution.isPalindrome(x)); }

TEST(checksTable) {
    checks(121, true);
    checks(-121, false);
    checks(10, false);
    checks(0, true);
    checks(1221, true);
    checks(12321, true);
    checks(2147483647, false);
}
""",
    versions=[
        dict(
            name='Compare as a string',
            idea='Convert to a string and compare characters from both ends.',
            approach=r"""
**String two pointers.** `std::to_string(x)`, then compare `s[i]` with `s[n-1-i]`.

* Time: **O(log n)** — the string has about log₁₀ n characters.
* Space: **O(log n)** — the string.
""",
            code=r"""
class PalindromeNumber {
public:
    bool isPalindrome(int x) {
        std::string s = std::to_string(x);
        for (int i = 0, j = std::ssize(s) - 1; i < j; ++i, --j) {
            if (s[i] != s[j]) return false;
        }
        return true;
    }
};
""",
            tc='log',
            sc='log',
            trace=r"""
function run(x) {
  const s = String(x);
  for (let i = 0, j = s.length - 1; i < j; i++, j--) {
    const ok = s[i] === s[j];
    A.step(`'${s[i]}' vs '${s[j]}': ${ok ? 'match' : 'mismatch'}.`, A.chars('x as text', s, { hl: { [i]: ok ? 'ok' : 'bad', [j]: ok ? 'ok' : 'bad' } }));
    if (!ok) { A.step('Not a palindrome.', A.text('Result', 'false', 'bad')); return; }
  }
  A.step('All pairs matched.', A.text('Result', 'true', 'ok'));
}
A.scenario('Odd length', 'x = 12321', () => run(12321));
""",
        ),
        dict(
            name='Reverse half the digits',
            idea='Reverse only the lower half of the digits and compare it with the upper half; no overflow, no strings.',
            approach=r"""
**Half reversal.** Negative numbers and numbers ending in 0 (except 0) are not palindromes. Pop digits from `x` onto `rev` while
`x > rev`. Then `x == rev` (even length) or `x == rev / 10` (odd length, the middle digit sits in `rev`).

* Time: **O(log n)** — half of the digits are processed.
* Space: **O(1)** — two ints.
""",
            code=r"""
class PalindromeNumber {
public:
    bool isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int rev = 0;
        while (x > rev) {
            rev = rev * 10 + x % 10;
            x /= 10;
        }
        return x == rev || x == rev / 10;
    }
};
""",
            trace=r"""
function run(x) {
  const orig = x;
  A.step('First, two quick checks: a negative number, or a number ending in 0 (other than 0 itself), can never be a palindrome.', A.chars('x', String(x)));
  if (x < 0 || (x % 10 === 0 && x !== 0)) { A.step(x < 0 ? 'A negative number has a minus sign on only one end, so it is not a palindrome.' : 'It ends in 0 but does not start with 0, so it is not a palindrome.', A.chars('x', String(x)), A.text('Result', 'false', 'bad')); return; }
  let rev = 0;
  A.step('Move digits from the end of x onto rev until rev has caught up with x.', A.chars('x', String(x)), A.vars({ x, rev }));
  while (x > rev) { const d = x % 10; rev = rev * 10 + d; x = Math.floor(x / 10); A.step(`Pop digit ${d}: x = ${x}, rev = ${rev}.`, A.chars('x', String(x)), A.chars('rev', String(rev), { hl: { [String(rev).length - 1]: 'ok' } }), A.vars({ x, rev })); }
  const ok = x === rev || x === Math.floor(rev / 10);
  A.step(x === rev ? `x and rev are both ${x}: an even-length palindrome.` : x === Math.floor(rev / 10) ? `Dropping the middle digit from rev gives ${Math.floor(rev / 10)}, which equals x: an odd-length palindrome.` : `${x} does not match ${rev}: not a palindrome.`, A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Odd length', 'x = 12321', () => run(12321));
A.scenario('Not a palindrome', 'x = 1231', () => run(1231));
A.scenario('Edge: negative', 'x = -121', () => run(-121));
""",
        ),
    ],
)
