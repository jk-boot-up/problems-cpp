"""1399. Count Largest Group"""

PROBLEM = dict(
    num=1399,
    slug='count-largest-group',
    title='Count Largest Group',
    diff='Easy',
    topic='Counting',
    spec=r"""
The numbers from 1 to `n` are grouped by their digit sum. Return how many groups have the largest size.

**Example**
```
13 → 4   ([1,10], [2,11], [3,12], [4,13])
2  → 2
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static LargestDigitSumGroups solution;

TEST(examples) {
    expectEqual(4, solution.countLargestGroup(13));
    expectEqual(2, solution.countLargestGroup(2));
    expectEqual(6, solution.countLargestGroup(15));
    expectEqual(5, solution.countLargestGroup(24));
    expectEqual(1, solution.countLargestGroup(10000));
}
""",
    versions=[
        dict(
            name='Digit sum of every number',
            idea='Compute each digit sum and count it.',
            approach=r"""
**Direct counting.** Digit sums are small, so a short array of counters is enough.

* Time: **O(n log n)** — all digits of all numbers.
* Space: **O(log n)** — one counter per digit sum.
""",
            code=r"""
class LargestDigitSumGroups {
public:
    int countLargestGroup(int n) {
        std::vector<int> size(9 * std::to_string(n).size() + 1);
        int max = 0, groups = 0;
        for (int i = 1; i <= n; ++i) {
            int sum = 0;
            for (int x = i; x > 0; x /= 10) sum += x % 10;
            max = std::max(max, ++size[sum]);
        }
        for (int s : size)
            if (s == max) ++groups;
        return groups;
    }
};
""",
            tc='nlogn',
            sc='logn',
            trace=r"""
function run(n) {
  const G = {}; A.step(`Group the numbers from 1 to ${n}.`, A.vars({ n })); for (let i = 1; i <= n; i++) { const s = [...String(i)].reduce((a, c) => a + +c, 0); (G[s] ??= []).push(i); A.step(`${i} has the digit sum ${s}.`, A.map('groups', Object.fromEntries(Object.entries(G).map(([k, v]) => [k, v.join(', ')])), { hl: s })); } const m = Math.max(...Object.values(G).map(v => v.length)), g = Object.values(G).filter(v => v.length === m).length; A.step(`${g} group${g === 1 ? '' : 's'} with ${m} number${m === 1 ? '' : 's'}.`, A.text('Result', g, 'ok'));
}
A.scenario('Up to 13', 'n = 13', () => run(13));
""",
        ),
        dict(
            name='Count by digits',
            idea='Compute how many numbers have each digit sum without visiting the numbers.',
            approach=r"""
**Digit DP.** Read `n` from the left. `free[s]` counts the prefixes with digit sum `s` that are already smaller than the prefix of `n`; they may take any next digit. The prefix equal to `n` may take a smaller digit and become free, or the digit of `n`. In the end, add `n` itself and remove the number 0.

* Time: **O(log² n)** — up to `9 · digits` sums for each digit, times 10.
* Space: **O(log n)** — one counter per digit sum.
""",
            code=r"""
class LargestDigitSumGroups {
public:
    int countLargestGroup(int n) {
        std::string digits = std::to_string(n);
        std::vector<int> free(9 * digits.size() + 1);
        int own = 0;
        for (char c : digits) {
            std::vector<int> next(free.size());
            for (int s = 0; s < std::ssize(free); ++s)
                for (int d = 0; d < 10 && free[s] > 0; ++d) next[s + d] += free[s];
            for (int d = 0; d < c - '0'; ++d) ++next[own + d];
            own += c - '0';
            free = std::move(next);
        }
        ++free[own];
        --free[0];
        int max = 0, groups = 0;
        for (int size : free) {
            if (size > max) {
                max = size;
                groups = 0;
            }
            if (size == max) ++groups;
        }
        return groups;
    }
};
""",
            trace=r"""
function run(n) {
  const D = String(n); let F = new Array(9 * D.length + 1).fill(0), o = 0; const V = h => A.arr('smaller prefixes by digit sum', F, { hl: h }); A.step(`Read ${n} digit by digit.`, A.chars('n', D), V({})); [...D].forEach((c, i) => { const N = F.map(() => 0); F.forEach((x, s) => { if (x) for (let d = 0; d < 10; d++) N[s + d] += x; }); const h = {}; for (let d = 0; d < +c; d++) { N[o + d]++; h[o + d] = 'cur'; } const was = F.some(Boolean); F = N; A.step(`Digit ${c}: ${was ? 'free prefixes take all digits; ' : ''}${+c ? `with ${+c === 1 ? '0' : `0 to ${c - 1}`}, the number becomes smaller than ${n}` : 'no smaller digit is possible here'}.`, A.chars('n', D, { hl: { [i]: 'cur' } }), V(h)); o += +c; }); F[o]++; F[0]--; A.step(`Add ${n} with digit sum ${o}, remove the number 0.`, A.arr('group sizes', F, { hl: { [o]: 'ok', 0: 'bad' } })); const m = Math.max(...F), g = F.filter(x => x === m).length; A.step(`Largest size: ${m}.`, A.arr('group sizes', F, { hl: Object.fromEntries(F.map((x, i) => [i, x === m ? 'ok' : ''])) })); A.step(`${g} group${g === 1 ? '' : 's'}.`, A.text('Result', g, 'ok'));
}
A.scenario('Two digits', 'n = 24', () => run(24));
A.scenario('Three digits', 'n = 120', () => run(120));
""",
        ),
    ],
)
