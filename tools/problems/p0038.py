"""38. Count and Say"""

PROBLEM = dict(
    num=38,
    slug='count-and-say',
    title='Count and Say',
    diff='Medium',
    topic='Strings',
    spec=r"""
`countAndSay(1) = "1"`; `countAndSay(n)` describes `countAndSay(n-1)` by saying, for each run of equal digits, the run length followed by the
digit. Return the `n`-th term.

**Example**
```
1 → "1",   2 → "11",   3 → "21",   4 → "1211",   5 → "111221"
```

**Constraints**
* `1 <= n <= 30`
""",
    test=r"""
static CountAndSay solution;

static void terms(int n, const std::string& expected) { expectEqual(expected, solution.countAndSay(n)); }

TEST(termsTable) {
    terms(1, "1");
    terms(2, "11");
    terms(3, "21");
    terms(4, "1211");
    terms(5, "111221");
    terms(6, "312211");
}
""",
    versions=[
        dict(
            name='Recursion and pattern matching',
            idea='Get the previous term by a call and split it into runs with a regular expression.',
            approach=r"""
**Regular expression.** The pattern `(.)\1*` matches one character and all following equal ones. Each match is replaced by its length and its character.

* Time: **O(Lₙ)** — `Lₙ` is the total length of all terms; the length grows by about 30 percent per term.
* Space: **O(Lₙ)** — the current terms and recursion depth `n`.
""",
            code=r"""
class CountAndSay {
public:
    std::string countAndSay(int n) {
        if (n == 1) return "1";
        static const std::regex run(R"((.)\1*)");
        std::string previous = countAndSay(n - 1), out;
        for (std::sregex_iterator match(previous.begin(), previous.end(), run), end; match != end; ++match) {
            out += std::to_string(match->length()) + match->str(1);
        }
        return out;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(n) {
  let s = '1'; A.step(`Term ${n} calls the method for term ${n - 1}, and so on down to 1.`, A.stack('open calls', [...Array(n - 1).keys()].map(i => `term ${n - i}`))); A.step('Term 1 is "1".', A.chars('term', s)); for (let k = 2; k <= n; k++) { const R = s.match(/(.)\1*/g); let p = 0; const H = {}; R.forEach((r, i) => { for (let j = 0; j < r.length; j++) H[p++] = i % 2 ? 'alt' : 'cur'; }); A.step(`Split into runs: ${R.join(', ')}.`, A.chars(`term ${k - 1}`, s, { hl: H })); s = R.map(r => r.length + r[0]).join(''); A.step(`Term ${k}: ${R.map(r => `${r.length} × ${r[0]}`).join(', ')}.`, A.chars(`term ${k}`, s)); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Six terms', 'n = 6', () => run(6));
""",
        ),
        dict(
            name='Run-length encoding',
            idea='Each term reads the previous one aloud: run-length encode it as (count, digit) pairs.',
            approach=r"""
**Iterate.** Starting from `"1"`, build each next term by scanning runs and appending `count` then `digit`.

* Time: **O(L)** — L is the total length of all terms produced (it grows by about 30% per step).
* Space: **O(L)** — the current term.
""",
            code=r"""
class CountAndSay {
public:
    std::string countAndSay(int n) {
        std::string s = "1";
        for (int k = 1; k < n; ++k) {
            std::string sb;
            for (int i = 0; i < std::ssize(s);) {
                int j = i;
                while (j < std::ssize(s) && s[j] == s[i]) ++j;
                sb += std::to_string(j - i);
                sb += s[i];
                i = j;
            }
            s = std::move(sb);
        }
        return s;
    }
};
""",
            trace=r"""
function run(n) {
  let s = '1';
  A.step('The first term is "1".', A.chars('term 1', s));
  for (let k = 2; k <= n; k++) {
    let out = '', i = 0; const runs = [];
    while (i < s.length) { let j = i; while (j < s.length && s[j] === s[i]) j++; runs.push(`${j - i}×${s[i]}`); out += (j - i) + s[i]; i = j; }
    A.step(`Read term ${k - 1} aloud: ${runs.map(r => r.replace('×', ' × ')).join(', ')} → "${out}".`, A.chars(`term ${k - 1}`, s), A.arr('runs', runs), A.chars(`term ${k}`, out, { hl: Object.fromEntries([...out].map((_, t) => [t, t % 2 ? 'sel' : 'alt'])) }));
    s = out;
  }
}
A.scenario('Up to term 6', 'n = 6', () => run(6));
""",
        ),
    ],
)
