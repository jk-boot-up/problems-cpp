"""2384. Largest Palindromic Number"""

PROBLEM = dict(
    num=2384,
    slug='largest-palindromic-number',
    title='Largest Palindromic Number',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Form the largest possible palindrome from some digits of `num`, without a leading zero.

**Example**
```
"444947137" → "7449447"
"00009"     → "9"
```

**Constraints**
* `1 <= num.length <= 10^5`
""",
    test=r"""
static LargestPalindrome solution;

TEST(examples) {
    expectEqual("7449447", solution.largestPalindromic("444947137"));
    expectEqual("9", solution.largestPalindromic("00009"));
    expectEqual("0", solution.largestPalindromic("0000"));
    expectEqual("1001", solution.largestPalindromic("0011"));
    expectEqual("0", solution.largestPalindromic("0"));
}
""",
    versions=[
        dict(
            name='Sort the digits',
            idea='In descending order, equal digits are neighbours and form the pairs.',
            approach=r"""
**Two neighbours at a time.** Go through the sorted digits. If two neighbours are equal, use them as a pair and move on by two; otherwise the first one is left over, and the first digit left over is the largest candidate for the middle. Pairs of zeros are skipped if nothing stands before them.

* Time: **O(n log n)** — sorting; then one pass.
* Space: **O(n)** — the digits and the result.
""",
            code=r"""
class LargestPalindrome {
public:
    std::string largestPalindromic(const std::string& num) {
        std::string digits = num;
        std::sort(digits.begin(), digits.end());
        std::string left, middle;
        for (int i = std::ssize(digits) - 1; i >= 0; --i) {
            if (i > 0 && digits[i] == digits[i - 1]) {
                if (digits[i] != '0' || !left.empty()) left += digits[i];
                --i;
            } else if (middle.empty()) {
                middle = digits[i];
            }
        }
        std::string result = left + middle + std::string(left.rbegin(), left.rend());
        return result.empty() ? "0" : result;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s) {
  const D = [...s].sort().reverse(), H = {}; let h = '', m = ''; A.step('The digits.', A.chars('num', s)); A.step('Sort them in descending order.', A.chars('sorted', D)); for (let i = 0; i < D.length; i++) { const p = D[i] === D[i + 1]; let t; const a = i; if (p) { if (D[i] === '0' && !h) { t = 'A pair of zeros must not be outside.'; H[a] = H[a + 1] = 'bad'; } else { h += D[i]; t = `Two times ${D[i]}: a pair.`; H[a] = H[a + 1] = 'ok'; } i++; } else if (!m) { m = D[i]; t = `${m} is left over: use it as the middle.`; H[a] = 'alt'; } else { t = `${D[i]} is left over and not needed.`; H[a] = 'bad'; } A.step(t, A.chars('sorted', D, { hl: { ...H } }), A.text('palindrome', `${h} ${m || '·'} ${[...h].reverse().join('')}`)); } const r = h + m + [...h].reverse().join('') || '0'; A.step(`Largest palindrome: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Pairs and a middle', '"444947137"', () => run('444947137'));
A.scenario('Zeros must not lead', '"0000910"', () => run('0000910'));
""",
        ),
        dict(
            name='Pairs outside, largest digit in the middle',
            idea='Place pairs from 9 down to 0 on both sides; the largest single digit goes to the center.',
            approach=r"""
**Length first, then size.** Every pair makes the number longer, so use all of them, the largest outside. Pairs of zeros are only allowed if another digit stands before them. Among the digits left over, the largest is the middle. If nothing can be used, only zeros exist: the answer is `"0"`.

* Time: **O(n)** — counting and building.
* Space: **O(n)** — the result.
""",
            code=r"""
class LargestPalindrome {
public:
    std::string largestPalindromic(const std::string& num) {
        std::vector<int> count(10);
        for (char c : num) ++count[c - '0'];
        std::string left, middle;
        for (int d = 9; d >= 0; --d) {
            const char digit = static_cast<char>('0' + d);
            if (middle.empty() && count[d] % 2 == 1) middle = digit;
            if (d > 0 || !left.empty()) left.append(count[d] / 2, digit);
        }
        std::string result = left + middle + std::string(left.rbegin(), left.rend());
        return result.empty() ? "0" : result;
    }
};
""",
            trace=r"""
function run(s) {
  const C = new Array(10).fill(0); [...s].forEach(c => C[c]++); let h = '', m = ''; A.step('Count the digits.', A.chars('num', s), A.arr('count', C)); for (let d = 9; d >= 0; d--) { if (!C[d]) continue; const p = C[d] >> 1, z = d === 0 && !h, n = m === '' && C[d] % 2; if (n) m = String(d); if (!z) h += String(d).repeat(p); A.step(`${d} occurs ${C[d]} time${C[d] > 1 ? 's' : ''}: ${p ? (z ? 'pairs of zeros must not be outside' : `${p} pair${p > 1 ? 's' : ''}`) : 'no pair'}${n ? '; largest single digit, take it for the middle' : ''}.`, A.arr('count', C, { hl: { [d]: 'cur' } }), A.text('palindrome', `${h} ${m || '·'} ${[...h].reverse().join('')}`)); } const r = h + m + [...h].reverse().join('') || '0'; A.step(`Largest palindrome: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Pairs and a middle', '"444947137"', () => run('444947137'));
A.scenario('Zeros must not lead', '"0000910"', () => run('0000910'));
A.scenario('Only zeros and one digit', '"00009"', () => run('00009'));
""",
        ),
    ],
)
