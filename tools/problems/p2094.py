"""2094. Finding 3-Digit Even Numbers"""

PROBLEM = dict(
    num=2094,
    slug='finding-3-digit-even-numbers',
    title='Finding 3-Digit Even Numbers',
    diff='Easy',
    topic='Enumeration',
    spec=r"""
Choose three of the given digits and join them in any order. Return all different even numbers without a leading zero, in ascending order.

**Example**
```
[2,1,3,0]   → [102,120,130,132,210,230,302,310,312,320]
[2,2,8,8,2] → [222,228,282,288,822,828,882]
[3,7,5]     → []
```

**Constraints**
* `3 <= digits.length <= 100`
""",
    test=r"""
static ThreeDigitEven solution;

TEST(examples) {
    expectEqual({102, 120, 130, 132, 210, 230, 302, 310, 312, 320}, solution.findEvenNumbers({2, 1, 3, 0}));
    expectEqual({222, 228, 282, 288, 822, 828, 882}, solution.findEvenNumbers({2, 2, 8, 8, 2}));
    expectEqual({}, solution.findEvenNumbers({3, 7, 5}));
}
""",
    versions=[
        dict(
            name='Combine all triples',
            idea='Choose three different indices and collect the numbers in a sorted set.',
            approach=r"""
**Brute force.** The set removes duplicates and sorts at the same time; it never holds more than 450 numbers.

* Time: **O(n³)** — all ordered triples.
* Space: **O(1)** — at most 450 numbers.
""",
            code=r"""
class ThreeDigitEven {
public:
    std::vector<int> findEvenNumbers(const std::vector<int>& digits) {
        std::set<int> found;
        int n = std::ssize(digits);
        for (int a = 0; a < n; ++a) {
            for (int b = 0; b < n; ++b) {
                for (int c = 0; c < n; ++c) {
                    if (a == b || b == c || a == c || digits[a] == 0 || digits[c] % 2 == 1) continue;
                    found.insert(100 * digits[a] + 10 * digits[b] + digits[c]);
                }
            }
        }
        return {found.begin(), found.end()};
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(D) {
  const S = new Set(), n = D.length, V = () => A.arr('found', [...S].sort((x, y) => x - y), { noIdx: true }); A.step('Choose three different indices.', A.arr('digits', D)); for (let a = 0; a < n; a++) { if (!D[a]) { A.step('0 cannot be the first digit.', A.arr('digits', D, { hl: { [a]: 'bad' } }), V()); continue; } for (let b = 0; b < n; b++) { if (a === b) continue; const N = []; for (let c = 0; c < n; c++) if (c !== a && c !== b && D[c] % 2 === 0) { const x = 100 * D[a] + 10 * D[b] + D[c]; N.push(x); S.add(x); } A.step(`Begin with ${D[a]}${D[b]}: ${N.length ? N.join(', ') : 'no even last digit is left'}.`, A.arr('digits', D, { hl: { [a]: 'cur', [b]: 'alt' } }), V()); } } A.step(`${S.size} numbers.`, A.arr('Result', [...S].sort((x, y) => x - y), { noIdx: true }));
}
A.scenario('Different digits', '[2,1,3,0]', () => run([2, 1, 3, 0]));
""",
        ),
        dict(
            name='Test all even numbers',
            idea='There are only 450 candidates, so check for each one whether its digits are available.',
            approach=r"""
**Turn the question around.** Count the given digits. Then go through 100, 102, …, 998 and compare the digits of each number with the counters. The results are sorted and different automatically.

* Time: **O(n)** — counting the digits; the 450 candidates are a constant.
* Space: **O(1)** — ten counters, besides the result.
""",
            code=r"""
class ThreeDigitEven {
public:
    std::vector<int> findEvenNumbers(const std::vector<int>& digits) {
        std::vector<int> count(10);
        for (int d : digits) ++count[d];
        std::vector<int> out;
        for (int x = 100; x < 1000; x += 2) {
            int a = x / 100, b = x / 10 % 10, c = x % 10;
            --count[a];
            --count[b];
            --count[c];
            if (count[a] >= 0 && count[b] >= 0 && count[c] >= 0) out.push_back(x);
            ++count[a];
            ++count[b];
            ++count[c];
        }
        return out;
    }
};
""",
            trace=r"""
function run(D) {
  const C = new Array(10).fill(0), O = []; D.forEach(d => C[d]++); A.step('Count the digits.', A.arr('digits', D), A.arr('count', C)); for (let h = 1; h < 10; h++) { if (!C[h]) continue; const N = []; for (let x = h * 100; x < h * 100 + 100; x += 2) { const c = C.slice(); [...String(x)].forEach(d => c[d]--); if (c.every(v => v >= 0)) N.push(x); } O.push(...N); A.step(`Numbers from ${h}00 to ${h}98: ${N.length ? N.join(', ') : 'none is possible'}.`, A.arr('count', C, { hl: { [h]: 'cur' } }), A.arr('found', O, { noIdx: true, hl: Object.fromEntries(N.map((_, i) => [O.length - 1 - i, 'ok'])) })); } A.step('For all other first digits, there is no such digit.', A.arr('count', C, { hl: Object.fromEntries(C.map((v, i) => [i, v ? '' : 'bad'])) })); A.step(`${O.length} numbers.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Different digits', '[2,1,3,0]', () => run([2, 1, 3, 0]));
A.scenario('Repeated digits', '[2,2,8,8,2,4]', () => run([2, 2, 8, 8, 2, 4]));
""",
        ),
    ],
)
