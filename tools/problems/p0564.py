"""564. Find the Closest Palindrome"""

PROBLEM = dict(
    num=564,
    slug='find-the-closest-palindrome',
    title='Find the Closest Palindrome',
    diff='Hard',
    topic='Math',
    spec=r"""
`n` is a number as a string. Return the closest palindrome that is not `n` itself; for equal distances, the smaller one.

**Example**
```
"123" → "121"
"1"   → "0"
```

**Constraints**
* up to `18` digits, `1 <= n < 10^18`
""",
    test=r"""
static ClosestPalindrome solution;

TEST(examples) {
    expectEqual("121", solution.nearestPalindromic("123"));
    expectEqual("0", solution.nearestPalindromic("1"));
    expectEqual("9", solution.nearestPalindromic("10"));
    expectEqual("9", solution.nearestPalindromic("11"));
    expectEqual("101", solution.nearestPalindromic("99"));
    expectEqual("999", solution.nearestPalindromic("1000"));
    expectEqual("1001", solution.nearestPalindromic("999"));
    expectEqual("88", solution.nearestPalindromic("89"));
    expectEqual("12344321", solution.nearestPalindromic("12345678"));
}
""",
    versions=[
        dict(
            name='Walk in both directions',
            idea='Test n - 1, n + 1, n - 2, n + 2, … until a palindrome appears.',
            approach=r"""
**Brute force.** Checking the smaller number first solves ties correctly. The distance can reach about `10^(d/2)`, so this is only usable up to roughly 14 digits.

* Time: **O(10^(d/2) · d)** — `d` digits.
* Space: **O(1)**
""",
            code=r"""
class ClosestPalindrome {
public:
    std::string nearestPalindromic(const std::string& n) {
        long long number = std::stoll(n);
        for (long long distance = 1;; ++distance) {
            if (number >= distance && isPalindrome(number - distance)) return std::to_string(number - distance);
            if (isPalindrome(number + distance)) return std::to_string(number + distance);
        }
    }

private:
    bool isPalindrome(long long x) {
        long long reversed = 0;
        for (long long rest = x; rest > 0; rest /= 10) reversed = 10 * reversed + rest % 10;
        return reversed == x;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(s) {
  const x = +s, P = q => String(q) === [...String(q)].reverse().join(''); A.step(`Go away from ${x} in both directions.`, A.vars({ n: x })); for (let d = 1; ; d++) { const a = P(x - d), b = P(x + d); A.step(`Distance ${d}: ${x - d} ${a ? 'is' : 'is not'}, ${x + d} ${b ? 'is' : 'is not'} a palindrome.`, A.arr('numbers', [x - d, x, x + d], { noIdx: true, hl: { 0: a ? 'ok' : 'bad', 2: b ? 'ok' : 'bad' } })); if (a || b) { const r = a ? x - d : x + d; if (a && b) A.step('Equal distance: take the smaller one.', A.arr('numbers', [x - d, x, x + d], { noIdx: true, hl: { 0: 'ok' } })); A.step(`Closest palindrome: ${r}.`, A.text('Result', r, 'ok')); return; } }
}
A.scenario('Several steps', '"226"', () => run('226'));
A.scenario('Longer walk', '"1230"', () => run('1230'));
""",
        ),
        dict(
            name='Five candidates',
            idea='Mirror the first half, once as it is and once raised or lowered by 1.',
            approach=r"""
**Only a few can be closest.** Mirroring the first half (with the middle digit) keeps the high digits, so the result is close. If the mirror image is `n` itself or lies on the far side, the prefix plus or minus 1 is better. If the number of digits changes, the candidates are `99…9` with one digit less and `10…01` with one more. Compare the five.

* Time: **O(d)** — `d` digits, a constant number of candidates.
* Space: **O(d)** — the strings.
""",
            code=r"""
class ClosestPalindrome {
public:
    std::string nearestPalindromic(const std::string& n) {
        int d = std::ssize(n);
        long long number = std::stoll(n), prefix = std::stoll(n.substr(0, (d + 1) / 2));
        std::vector<long long> candidates = {power(d - 1) - 1, power(d) + 1, mirror(prefix - 1, d), mirror(prefix, d),
                                             mirror(prefix + 1, d)};
        long long best = -1;
        for (long long c : candidates) {
            if (c == number || c < 0) continue;
            long long now = std::abs(c - number), before = std::abs(best - number);
            if (best < 0 || now < before || (now == before && c < best)) best = c;
        }
        return std::to_string(best);
    }

private:
    long long mirror(long long prefix, int digits) {
        long long result = prefix;
        for (long long rest = digits % 2 == 0 ? prefix : prefix / 10; rest > 0; rest /= 10)
            result = 10 * result + rest % 10;
        return result;
    }

    long long power(int exponent) {
        long long p = 1;
        while (exponent-- > 0) p *= 10;
        return p;
    }
};
""",
            trace=r"""
function run(s) {
  const d = s.length, x = Number(s), p = Number(s.slice(0, Math.ceil(d / 2))), mi = q => { let r = q; for (let t = d % 2 ? Math.floor(q / 10) : q; t > 0; t = Math.floor(t / 10)) r = 10 * r + t % 10; return r; }; const C = [[10 ** (d - 1) - 1, 'one digit less'], [10 ** d + 1, 'one digit more'], [mi(p - 1), `mirror ${p - 1}`], [mi(p), `mirror ${p}`], [mi(p + 1), `mirror ${p + 1}`]]; A.step(`The first half is ${p}.`, A.chars('n', s, { range: [0, Math.ceil(d / 2) - 1] })); let b = -1; const L = C.map(c => `${c[0]} (${c[1]})`); A.step('Five candidates.', A.arr('candidates', L)); C.forEach(([c, t], i) => { if (c === x) { A.step(`${c} is the number itself: not allowed.`, A.arr('candidates', L, { hl: { [i]: 'bad' } })); return; } const n = Math.abs(c - x), o = Math.abs(b - x), w = b < 0 || n < o || (n === o && c < b); if (w) b = c; A.step(`${c} has the distance ${n}${w ? ': the best so far' : ''}.`, A.arr('candidates', L, { hl: { [i]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); }); A.step(`Closest palindrome: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Middle digit changes', '"123"', () => run('123'));
A.scenario('Already a palindrome', '"1221"', () => run('1221'));
A.scenario('Fewer digits', '"1000"', () => run('1000'));
""",
        ),
    ],
)
