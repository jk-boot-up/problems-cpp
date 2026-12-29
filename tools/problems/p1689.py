"""1689. Partitioning Into Minimum Number Of Deci-Binary Numbers"""

PROBLEM = dict(
    num=1689,
    slug='partitioning-into-minimum-number-of-deci-binary-numbers',
    title='Partitioning Into Minimum Number Of Deci-Binary Numbers',
    diff='Medium',
    topic='Greedy',
    spec=r"""
A deci-binary number has only the digits 0 and 1 and no leading zeros. Return the smallest count of such numbers with the sum `n` (given as text).

**Example**
```
"32"    → 3   (10 + 11 + 11)
"82734" → 8
```

**Constraints**
* up to `10^5` digits
""",
    test=r"""
static DeciBinaryPartition solution;

TEST(examples) {
    expectEqual(3, solution.minPartitions("32"));
    expectEqual(8, solution.minPartitions("82734"));
    expectEqual(9, solution.minPartitions("27346209830709182346"));
}
""",
    versions=[
        dict(
            name='Subtract the numbers really',
            idea='Take away one deci-binary number after the other until 0 is left.',
            approach=r"""
**Simulation.** In each round, subtract 1 from every digit that is not 0. This is the largest deci-binary number that fits below the rest.

* Time: **O(n)** — at most nine rounds over all digits.
* Space: **O(n)** — the digits.
""",
            code=r"""
class DeciBinaryPartition {
public:
    int minPartitions(const std::string& n) {
        std::string digits = n;
        int count = 0;
        while (true) {
            bool changed = false;
            for (int i = 0; i < std::ssize(digits); ++i) {
                if (digits[i] == '0') continue;
                --digits[i];
                changed = true;
            }
            if (!changed) return count;
            ++count;
        }
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let d = [...s].map(Number), c = 0; A.step('Subtract 1 wherever it is possible.', A.arr('rest', d, { noIdx: true })); while (d.some(x => x)) { const p = d.map(x => (x ? 1 : 0)); d = d.map(x => Math.max(0, x - 1)); c++; A.step(`Subtract ${+p.join('')}.`, A.arr('number', p, { noIdx: true, hl: Object.fromEntries(p.map((x, i) => [i, x ? 'ok' : ''])) }), A.arr('rest', d, { noIdx: true }), A.vars({ count: c })); } A.step('Nothing is left.', A.arr('rest', d, { noIdx: true })); A.step(`${c} numbers.`, A.text('Result', c, 'ok'));
}
A.scenario('Two digits', '"32"', () => run('32'));
A.scenario('Five digits', '"42531"', () => run('42531'));
""",
        ),
        dict(
            name='Largest digit',
            idea='Each deci-binary number adds at most 1 to every place, so the largest digit decides.',
            approach=r"""
**Lower limit that is reached.** A digit `d` needs at least `d` numbers with a 1 in this place. With as many numbers as the largest digit, all places can be filled independently: number `i` has a 1 wherever the digit is at least `i`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class DeciBinaryPartition {
public:
    int minPartitions(const std::string& n) {
        int largest = 0;
        for (char c : n) largest = std::max(largest, c - '0');
        return largest;
    }
};
""",
            trace=r"""
function run(s) {
  let m = 0; A.step('Search the largest digit.', A.chars('n', s)); [...s].forEach((c, i) => { const b = +c > m; m = Math.max(m, +c); A.step(`${c}: ${b ? 'a new maximum' : 'not larger'}.`, A.chars('n', s, { hl: { [i]: b ? 'ok' : 'cur' } }), A.vars({ largest: m })); }); const G = [...Array(m).keys()].map(i => [...s].map(c => (+c > i ? 1 : 0))); A.step(`These ${m} numbers have the sum ${s}.`, A.grid('deci-binary numbers', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, 'ok']] : [])))) })); A.step(`${m} numbers.`, A.text('Result', m, 'ok'));
}
A.scenario('Two digits', '"32"', () => run('32'));
A.scenario('Five digits', '"42531"', () => run('42531'));
""",
        ),
    ],
)
