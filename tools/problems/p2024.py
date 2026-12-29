"""2024. Maximize the Confusion of an Exam"""

PROBLEM = dict(
    num=2024,
    slug='maximize-the-confusion-of-an-exam',
    title='Maximize the Confusion of an Exam',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
`answerKey` consists of `T` and `F`. Change at most `k` answers and return the greatest possible number of equal answers in a row.

**Example**
```
"TTFF", k = 2     → 4
"TFFT", k = 1     → 3
"TTFTTFTT", k = 1 → 5
```

**Constraints**
* `1 <= k <= n <= 5 * 10^4`
""",
    test=r"""
static ExamConfusion solution;

TEST(examples) {
    expectEqual(4, solution.maxConsecutiveAnswers("TTFF", 2));
    expectEqual(3, solution.maxConsecutiveAnswers("TFFT", 1));
    expectEqual(5, solution.maxConsecutiveAnswers("TTFTTFTT", 1));
    expectEqual(1, solution.maxConsecutiveAnswers("F", 1));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Go right from every start until both letters occur too often.',
            approach=r"""
**Brute force.** The same test, but the counters start again for every start.

* Time: **O(n²)** — all windows.
* Space: **O(1)**
""",
            code=r"""
class ExamConfusion {
public:
    int maxConsecutiveAnswers(const std::string& answerKey, int k) {
        int best = 0;
        for (int from = 0; from < std::ssize(answerKey); ++from) {
            int trues = 0, falses = 0;
            for (int i = from; i < std::ssize(answerKey); ++i) {
                if (answerKey[i] == 'T') ++trues;
                else ++falses;
                if (std::min(trues, falses) > k) break;
                best = std::max(best, i - from + 1);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, k) {
  let b = 0; A.step('Extend from every start.', A.chars('answers', s)); for (let f = 0; f < s.length; f++) { const c = { T: 0, F: 0 }; let i = f; for (; i < s.length; i++) { c[s[i]]++; if (Math.min(c.T, c.F) > k) break; } b = Math.max(b, i - f); A.step(`From ${f}: length ${i - f}${i < s.length ? `, then ${s[i]} would be too much` : ', up to the end'}.`, A.chars('answers', s, { range: [f, i - 1], hl: i < s.length ? { [i]: 'bad' } : {} }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One change', 'k = 1', () => run('TTFTTFTT', 1));
""",
        ),
        dict(
            name='A window with few changes',
            idea='A window works if the rarer letter occurs at most k times.',
            approach=r"""
**Change the minority.** In a window, all answers become equal if the rarer letter is changed. While `min(#T, #F) > k`, move the left border. Checking both letters at once makes one pass sufficient.

* Time: **O(n)** — both borders only move to the right.
* Space: **O(1)** — two counters.
""",
            code=r"""
class ExamConfusion {
public:
    int maxConsecutiveAnswers(const std::string& answerKey, int k) {
        int trues = 0, falses = 0, from = 0, best = 0;
        for (int i = 0; i < std::ssize(answerKey); ++i) {
            if (answerKey[i] == 'T') ++trues;
            else ++falses;
            while (std::min(trues, falses) > k) {
                if (answerKey[from++] == 'T') --trues;
                else --falses;
            }
            best = std::max(best, i - from + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, k) {
  const c = { T: 0, F: 0 }; let f = 0, b = 0; A.step(`At most ${k} change${k > 1 ? 's' : ''} in the window.`, A.chars('answers', s)); for (let i = 0; i < s.length; i++) { c[s[i]]++; const o = f; while (Math.min(c.T, c.F) > k) c[s[f++]]--; b = Math.max(b, i - f + 1); const m = c.T < c.F ? 'T' : 'F', h = {}; for (let j = f; j <= i; j++) h[j] = s[j] === m ? 'alt' : 'ok'; A.step(`Add ${s[i]}${f > o ? `, remove ${f - o} on the left` : ''}: ${c.T} T and ${c.F} F.`, A.chars('answers', s, { range: [f, i], hl: h }), A.vars({ length: i - f + 1, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One change', 'k = 1', () => run('TTFTTFTT', 1));
A.scenario('Everything can be equal', 'k = 2', () => run('TTFF', 2));
""",
        ),
    ],
)
