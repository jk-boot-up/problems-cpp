"""1903. Largest Odd Number in String"""

PROBLEM = dict(
    num=1903,
    slug='largest-odd-number-in-string',
    title='Largest Odd Number in String',
    diff='Easy',
    topic='Greedy',
    spec=r"""
Return the largest odd number that is a non-empty substring of `num`, or `""` if there is none.

**Example**
```
"52"    → "5"
"4206"  → ""
"35427" → "35427"
```

**Constraints**
* `1 <= num.length <= 10^5`, no leading zeros
""",
    test=r"""
static LargestOddNumber solution;

TEST(examples) {
    expectEqual("5", solution.largestOddNumber("52"));
    expectEqual("", solution.largestOddNumber("4206"));
    expectEqual("35427", solution.largestOddNumber("35427"));
}
""",
    versions=[
        dict(
            name='Test all substrings',
            idea='Go through every substring and keep the largest odd one.',
            approach=r"""
**Brute force.** Compare numbers as texts: first by length, then by digits. Substrings with a leading zero are skipped; they never win.

* Time: **O(n³)** — `n²` substrings, copied and compared.
* Space: **O(n)** — the best substring.
""",
            code=r"""
class LargestOddNumber {
public:
    std::string largestOddNumber(const std::string& num) {
        std::string best = "";
        for (int i = 0; i < std::ssize(num); ++i) {
            if (num[i] == '0') continue;
            for (int j = i; j < std::ssize(num); ++j) {
                if ((num[j] - '0') % 2 == 0) continue;
                std::string part = num.substr(i, j + 1 - i);
                if (std::ssize(part) > std::ssize(best) ||
                    (std::ssize(part) == std::ssize(best) && part.compare(best) > 0))
                    best = part;
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(s) {
  let b = ''; A.step('Look at all substrings with an odd last digit.', A.chars('num', s)); for (let i = 0; i < s.length; i++) for (let j = i; j < s.length; j++) { if (+s[j] % 2 === 0 || s[i] === '0') continue; const p = s.slice(i, j + 1), w = p.length > b.length || (p.length === b.length && p > b); if (w) b = p; A.step(`${p}${w ? ' is the largest so far' : ' is smaller'}.`, A.chars('num', s, { range: [i, j], hl: { [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(b ? `${b}.` : 'No odd number.', A.text('Result', b || '""', b ? 'ok' : 'bad'));
}
A.scenario('Even digits at the end', '"73542"', () => run('73542'));
""",
        ),
        dict(
            name='Last odd digit',
            idea='The best substring starts at the beginning and ends at the last odd digit.',
            approach=r"""
**Search from the end.** A number is odd exactly if its last digit is odd. Among all substrings with an odd end, the longest is the largest, since there are no leading zeros. So remove even digits from the end.

* Time: **O(n)** — at most one pass.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class LargestOddNumber {
public:
    std::string largestOddNumber(const std::string& num) {
        int end = std::ssize(num);
        while (end > 0 && (num[end - 1] - '0') % 2 == 0) --end;
        return num.substr(0, end);
    }
};
""",
            trace=r"""
function run(s) {
  let e = s.length; const h = {}; A.step('Only the last digit decides whether a number is odd.', A.chars('num', s)); while (e) { const o = +s[e - 1] % 2; if (!o) h[e - 1] = 'bad'; A.step(`${s[e - 1]} is ${o ? 'odd: stop' : 'even: leave it out'}.`, A.chars('num', s, { hl: { ...h, ...(o ? { [e - 1]: 'ok' } : {}) } })); if (o) break; e--; } A.step(e ? `Everything up to index ${e - 1} belongs to the answer.` : 'All digits are even.', A.chars('num', s, { hl: Object.fromEntries([...s].map((_, i) => [i, i < e ? 'ok' : 'bad'])) })); A.step(e ? `${s.slice(0, e)}.` : 'No odd number.', A.text('Result', e ? s.slice(0, e) : '""', e ? 'ok' : 'bad'));
}
A.scenario('Even digits at the end', '"735420"', () => run('735420'));
A.scenario('No odd digit', '"4206"', () => run('4206'));
""",
        ),
    ],
)
