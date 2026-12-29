"""967. Numbers With Same Consecutive Differences"""

PROBLEM = dict(
    num=967,
    slug='numbers-with-same-consecutive-differences',
    title='Numbers With Same Consecutive Differences',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Return all numbers with `n` digits in which neighbouring digits differ by exactly `k`. Leading zeros are not allowed; any order will do.

**Example**
```
n = 3, k = 7 → [181,292,707,818,929]
n = 2, k = 1 → [10,12,21,23,32,34,43,45,54,56,65,67,76,78,87,89,98]
```

**Constraints**
* `2 <= n <= 9`, `0 <= k <= 9`
""",
    test=r"""
static SameDifferences solution;

static std::vector<int> sorted(std::vector<int> a) {
    std::sort(a.begin(), a.end());
    return a;
}

TEST(examples) {
    expectEqual({181, 292, 707, 818, 929}, sorted(solution.numsSameConsecDiff(3, 7)));
    expectEqual({10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98},
                sorted(solution.numsSameConsecDiff(2, 1)));
    expectEqual({11, 22, 33, 44, 55, 66, 77, 88, 99}, sorted(solution.numsSameConsecDiff(2, 0)));
    expectEqual({90}, sorted(solution.numsSameConsecDiff(2, 9)));
}
""",
    versions=[
        dict(
            name='Level by level',
            idea='Extend all numbers of one length to the next length.',
            approach=r"""
**Breadth-first.** The list starts with 1 to 9. In every round, each number is replaced by its extensions. No recursion is needed, and the order stays ascending.

* Time: **O(2^n)** — the lists at most double.
* Space: **O(2^n)** — the current list.
""",
            code=r"""
class SameDifferences {
public:
    std::vector<int> numsSameConsecDiff(int n, int k) {
        std::vector<int> level = {1, 2, 3, 4, 5, 6, 7, 8, 9};
        for (int length = 2; length <= n; ++length) {
            std::vector<int> next;
            for (int number : level) {
                int last = number % 10;
                if (last >= k) next.push_back(10 * number + last - k);
                if (k > 0 && last + k <= 9) next.push_back(10 * number + last + k);
            }
            level = std::move(next);
        }
        return level;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(n, k) {
  let L = [1, 2, 3, 4, 5, 6, 7, 8, 9]; A.step('All first digits.', A.arr('numbers', L, { noIdx: true })); for (let l = 2; l <= n; l++) { const N = []; const D = {}; L.forEach((x, i) => { const d = x % 10, e = [...new Set([d - k, d + k])].filter(y => y >= 0 && y <= 9); if (!e.length) D[i] = 'bad'; e.forEach(y => N.push(10 * x + y)); }); A.step(`Length ${l}: ${Object.keys(D).length || 'none'} of them cannot be extended.`, A.arr('numbers', L, { noIdx: true, hl: D })); L = N; A.step(`${L.length} numbers with ${l} digits.`, A.arr('numbers', L, { noIdx: true })); } A.step(`${L.length} numbers.`, A.arr('Result', L, { noIdx: true }));
}
A.scenario('Large difference', 'n = 3, k = 7', () => run(3, 7));
""",
        ),
        dict(
            name='Append digit by digit',
            idea='From the last digit, only two next digits are possible.',
            approach=r"""
**Depth-first search.** Start with each digit from 1 to 9 and append `last - k` and `last + k` if they are digits. For `k = 0` both are the same, so only one may be used.

* Time: **O(2^n)** — at most two choices per digit.
* Space: **O(2^n)** — the result; the recursion is only `n` deep.
""",
            code=r"""
class SameDifferences {
public:
    std::vector<int> numsSameConsecDiff(int n, int k) {
        std::vector<int> out;
        for (int first = 1; first <= 9; ++first) extend(first, n - 1, k, out);
        return out;
    }

private:
    void extend(int number, int left, int k, std::vector<int>& out) {
        if (left == 0) {
            out.push_back(number);
            return;
        }
        int last = number % 10;
        if (last - k >= 0) extend(10 * number + last - k, left - 1, k, out);
        if (k > 0 && last + k <= 9) extend(10 * number + last + k, left - 1, k, out);
    }
};
""",
            trace=r"""
function run(n, k) {
  const O = []; A.step(`Numbers with ${n} digits and the difference ${k}.`, A.vars({ n, k })); const f = s => { if (s.length === n) { O.push(+s); A.step(`${s} is complete.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((_, i) => [i, 'ok'])) }), A.arr('found', O, { noIdx: true })); return; } const l = +s.at(-1), N = [...new Set([l - k, l + k])].filter(x => x >= 0 && x <= 9); A.step(N.length ? `After ${l} can follow ${N.join(' or ')}.` : `After ${l}, no digit is possible.`, A.chars('number', s, { hl: { [s.length - 1]: N.length ? 'cur' : 'bad' } }), A.arr('found', O, { noIdx: true })); N.forEach(x => f(s + x)); }; for (let d = 1; d <= 9; d++) f(String(d)); A.step(`${O.length} numbers.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Large difference', 'n = 3, k = 7', () => run(3, 7));
A.scenario('Mostly dead ends', 'n = 3, k = 8', () => run(3, 8));
""",
        ),
    ],
)
