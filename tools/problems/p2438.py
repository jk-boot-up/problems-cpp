"""2438. Range Product Queries of Powers"""

PROBLEM = dict(
    num=2438,
    slug='range-product-queries-of-powers',
    title='Range Product Queries of Powers',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
`powers` is the sorted array of the fewest powers of 2 that sum to `n`. For every query `[l, r]`, return `powers[l] · … · powers[r]` modulo `10^9 + 7`.

**Example**
```
n = 15, queries = [[0,1],[2,2],[0,3]] → [2,4,64]
n = 2, queries = [[0,0]]              → [2]
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^5` queries
""",
    test=r"""
static PowerRangeProducts solution;

TEST(examples) {
    expectEqual({2, 4, 64}, solution.productQueries(15, {{0, 1}, {2, 2}, {0, 3}}));
    expectEqual({2}, solution.productQueries(2, {{0, 0}}));
    expectEqual({8}, solution.productQueries(9, {{0, 1}}));
    expectEqual({162830473}, solution.productQueries(508562502, {{0, 10}}));
}
""",
    versions=[
        dict(
            name='Multiply the range',
            idea='Multiply up to 30 powers for each query.',
            approach=r"""
**Direct solution.** Extract the powers bit by bit and multiply modulo `10^9 + 7`.

* Time: **O(q log n)** — up to 30 factors per query.
* Space: **O(1)** — at most 30 powers.
""",
            code=r"""
class PowerRangeProducts {
public:
    std::vector<int> productQueries(int n, const std::vector<std::vector<int>>& queries) {
        std::vector<int> powers;
        for (int rest = n; rest > 0; rest &= rest - 1) powers.push_back(rest & -rest);
        std::vector<int> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            long long product = 1;
            for (int j = queries[i][0]; j <= queries[i][1]; ++j) product = product * powers[j] % 1'000'000'007;
            out[i] = static_cast<int>(product);
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(n, Q) {
  const P = []; let r = n; A.step('Take off the lowest 1 bit again and again.', A.chars('bits', n.toString(2))); while (r) { const l = r & -r; P.push(l); r &= r - 1; A.step(`Lowest bit ${l}, rest ${r}.`, A.arr('powers', P), A.vars({ rest: r })); } const o = Q.map(([a, b]) => { const v = P.slice(a, b + 1).reduce((x, y) => x * y % 1000000007, 1); A.step(`Query ${a} to ${b}: ${P.slice(a, b + 1).join(' × ')} = ${v}.`, A.arr('powers', P, { range: [a, b], hl: Object.fromEntries([...Array(b - a + 1).keys()].map(i => [a + i, 'ok'])) })); return v; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Four powers', 'n = 15', () => run(15, [[0, 1], [2, 2], [0, 3]]));
""",
        ),
        dict(
            name='Add the exponents',
            idea='A product of powers of two is a power of two whose exponent is the sum.',
            approach=r"""
**Prefix sums of exponents.** The powers are the 1 bits of `n`. Store the prefix sums of their exponents. A query needs `2^(sum of exponents)`; the sum is at most 435, so all powers of 2 up to there are computed in advance.

* Time: **O(log n + q)** — constant time per query.
* Space: **O(1)** — at most 30 prefix sums and 436 powers.
""",
            code=r"""
class PowerRangeProducts {
public:
    std::vector<int> productQueries(int n, const std::vector<std::vector<int>>& queries) {
        std::vector<int> prefix(std::popcount(static_cast<unsigned>(n)) + 1);
        std::vector<int> power(436);
        int count = 0;
        for (int bit = 0; bit < 30; ++bit) {
            if (((n >> bit) & 1) == 0) continue;
            prefix[count + 1] = prefix[count] + bit;
            ++count;
        }
        power[0] = 1;
        for (int i = 1; i < std::ssize(power); ++i) power[i] = 2 * power[i - 1] % 1'000'000'007;
        std::vector<int> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = power[prefix[queries[i][1] + 1] - prefix[queries[i][0]]];
        return out;
    }
};
""",
            trace=r"""
function run(n, Q) {
  const E = [...n.toString(2)].reverse().map((b, i) => (b === '1' ? i : -1)).filter(i => i >= 0), p = [0]; A.step(`${n} is ${n.toString(2)} in binary.`, A.chars('bits', n.toString(2))); E.forEach(e => p.push(p.at(-1) + e)); A.step('Each 1 bit is a power of 2.', A.arr('powers', E.map(e => 2 ** e)), A.arr('exponents', E)); A.step('Prefix sums of the exponents.', A.arr('exponents', E), A.arr('prefix', p)); const o = Q.map(([l, r]) => { const s = p[r + 1] - p[l], v = Number(2n ** BigInt(s) % 1000000007n); A.step(`Query ${l} to ${r}: exponent ${p[r + 1]} − ${p[l]} = ${s}, product ${v}.`, A.arr('powers', E.map(e => 2 ** e), { range: [l, r] }), A.arr('prefix', p, { hl: { [r + 1]: 'ok', [l]: 'alt' } })); return v; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Four powers', 'n = 15', () => run(15, [[0, 1], [2, 2], [0, 3]]));
A.scenario('Gaps between the bits', 'n = 1354', () => run(1354, [[0, 4], [1, 3], [3, 4]]));
""",
        ),
    ],
)
