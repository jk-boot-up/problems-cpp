"""2657. Find the Prefix Common Array of Two Arrays"""

PROBLEM = dict(
    num=2657,
    slug='find-the-prefix-common-array-of-two-arrays',
    title='Find the Prefix Common Array of Two Arrays',
    diff='Medium',
    topic='Counting',
    spec=r"""
`A` and `B` are permutations of `1 … n`. Return the array `C` in which `C[i]` is the number of values that occur in both `A[0..i]` and `B[0..i]`.

**Example**
```
A = [1,3,2,4], B = [3,1,2,4] → [0,2,3,4]
A = [2,3,1], B = [3,1,2]     → [0,1,3]
```

**Constraints**
* `1 <= n <= 50`
""",
    test=r"""
static PrefixCommonArray solution;

TEST(examples) {
    expectEqual({0, 2, 3, 4}, solution.findThePrefixCommonArray({1, 3, 2, 4}, {3, 1, 2, 4}));
    expectEqual({0, 1, 3}, solution.findThePrefixCommonArray({2, 3, 1}, {3, 1, 2}));
    expectEqual({1}, solution.findThePrefixCommonArray({1}, {1}));
}
""",
    versions=[
        dict(
            name='Intersect bit sets',
            idea='Represent both prefixes as bits and count the common ones.',
            approach=r"""
**Up to 63 values.** Every prefix is a `long long` with one bit per value. The AND of both holds the common values; `std::popcount` counts them. The limit of 50 makes this possible.

* Time: **O(n)** — constant work per index.
* Space: **O(1)** — two numbers besides the result.
""",
            code=r"""
class PrefixCommonArray {
public:
    std::vector<int> findThePrefixCommonArray(const std::vector<int>& A, const std::vector<int>& B) {
        std::vector<int> out(A.size());
        long long a = 0, b = 0;
        for (int i = 0; i < std::ssize(A); ++i) {
            a |= 1LL << A[i];
            b |= 1LL << B[i];
            out[i] = std::popcount(static_cast<unsigned long long>(a & b));
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, b) {
  const n = a.length, F = s => [...Array(n).keys()].map(i => (s.has(i + 1) ? 1 : 0)), P = new Set(), Q = new Set(), o = a.map(() => ''); A.step('One bit for each value from 1 to n.', A.arr('A', a), A.arr('B', b)); a.forEach((x, i) => { P.add(x); Q.add(b[i]); const c = F(P).map((p, j) => p & F(Q)[j]); o[i] = c.reduce((p, q) => p + q); A.step(`Set the bits for ${x} in A and ${b[i]} in B: ${o[i]} in common.`, A.arr('bits of A', F(P), { noIdx: true }), A.arr('bits of B', F(Q), { noIdx: true }), A.arr('common', c, { noIdx: true, hl: Object.fromEntries(c.map((y, j) => [j, y ? 'ok' : ''])) }), A.arr('C', o)); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Four numbers', 'n = 4', () => run([1, 3, 2, 4], [3, 1, 2, 4]));
""",
        ),
        dict(
            name='Count numbers seen twice',
            idea='A number is common as soon as it has been seen for the second time.',
            approach=r"""
**One marker array.** Every value occurs exactly once in each array. Mark `A[i]` and `B[i]`; if a value is already marked, its other copy came before, so the number of common values grows by 1.

* Time: **O(n)** — two values per index.
* Space: **O(n)** — the markers.
""",
            code=r"""
class PrefixCommonArray {
public:
    std::vector<int> findThePrefixCommonArray(const std::vector<int>& A, const std::vector<int>& B) {
        std::vector<bool> seen(A.size() + 1);
        std::vector<int> out(A.size());
        int common = 0;
        for (int i = 0; i < std::ssize(A); ++i) {
            for (int x : std::vector<int>{A[i], B[i]}) {
                if (seen[x]) ++common;
                seen[x] = true;
            }
            out[i] = common;
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  const S = {}, o = a.map(() => ''); let c = 0; A.step('Count how often each value was seen.', A.arr('A', a), A.arr('B', b)); a.forEach((x, i) => { const t = []; for (const y of [x, b[i]]) { S[y] = (S[y] || 0) + 1; if (S[y] === 2) { c++; t.push(y); } } o[i] = c; A.step(`Values ${x} and ${b[i]}: ${t.length ? `${t.join(' and ')} now seen twice` : 'nothing is complete'}.`, A.arr('A', a, { hl: { [i]: 'cur' } }), A.arr('B', b, { hl: { [i]: 'cur' } }), A.map('times seen', S), A.arr('C', o, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Four numbers', 'n = 4', () => run([1, 3, 2, 4], [3, 1, 2, 4]));
A.scenario('Opposite order', 'n = 5', () => run([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]));
""",
        ),
    ],
)
