"""1769. Minimum Number of Operations to Move All Balls to Each Box"""

PROBLEM = dict(
    num=1769,
    slug='minimum-number-of-operations-to-move-all-balls-to-each-box',
    title='Minimum Number of Operations to Move All Balls to Each Box',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
`boxes[i]` is `'1'` if box `i` holds a ball. One operation moves a ball to a neighbouring box. Return for each box how many operations bring all balls into it, always starting from the original state.

**Example**
```
"110"    → [1,1,3]
"001011" → [11,8,5,4,3,4]
```

**Constraints**
* `1 <= n <= 2000`
""",
    test=r"""
static MoveAllBalls solution;

TEST(examples) {
    expectEqual({1, 1, 3}, solution.minOperations("110"));
    expectEqual({11, 8, 5, 4, 3, 4}, solution.minOperations("001011"));
    expectEqual({0}, solution.minOperations("1"));
}
""",
    versions=[
        dict(
            name='Add up all distances',
            idea='Sum the distances of all balls for each box.',
            approach=r"""
**Brute force.** A ball in box `j` needs `|i - j|` operations to box `i`.

* Time: **O(n²)** — all pairs of boxes.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MoveAllBalls {
public:
    std::vector<int> minOperations(const std::string& boxes) {
        int n = std::ssize(boxes);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (boxes[j] == '1') out[i] += std::abs(i - j);
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  const B = [...s].flatMap((c, i) => (c === '1' ? [i] : [])), R = [...s].map(() => ''); A.step(`Balls lie in the boxes ${B.join(', ')}.`, A.chars('boxes', s, { hl: Object.fromEntries(B.map(i => [i, 'alt'])) })); for (let i = 0; i < s.length; i++) { const D = B.map(j => Math.abs(i - j)); R[i] = D.reduce((a, b) => a + b, 0); A.step(`Box ${i}: ${D.join(' + ')} = ${R[i]}.`, A.chars('boxes', s, { hl: { ...Object.fromEntries(B.map(j => [j, 'alt'])), [i]: 'cur' } }), A.arr('operations', R, { hl: { [i]: 'ok' } })); } A.step('All boxes.', A.arr('Result', R));
}
A.scenario('Three balls', '"001011"', () => run('001011'));
""",
        ),
        dict(
            name='Cost grows by the number of balls',
            idea='One box further, every ball on this side costs one operation more.',
            approach=r"""
**Two directions.** From left to right: `balls` is the number of balls on the left, `cost` the operations to bring them here. For the next box, `cost` grows by `balls`. Do the same from the right and add both.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MoveAllBalls {
public:
    std::vector<int> minOperations(const std::string& boxes) {
        int n = std::ssize(boxes);
        std::vector<int> out(n);
        for (int i = 0, balls = 0, cost = 0; i < n; ++i) {
            out[i] += cost;
            balls += boxes[i] - '0';
            cost += balls;
        }
        for (int i = n - 1, balls = 0, cost = 0; i >= 0; --i) {
            out[i] += cost;
            balls += boxes[i] - '0';
            cost += balls;
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, R = new Array(n).fill(0); A.step('First collect the balls from the left.', A.chars('boxes', s), A.arr('operations', R)); for (const d of [1, -1]) { let b = 0, c = 0; for (let k = 0; k < n; k++) { const i = d > 0 ? k : n - 1 - k; R[i] += c; A.step(`Box ${i}: ${b} ball${b === 1 ? '' : 's'} from the ${d > 0 ? 'left' : 'right'} cost ${c}.`, A.chars('boxes', s, { range: d > 0 ? [0, i] : [i, n - 1], hl: { [i]: 'cur' } }), A.arr('operations', R, { hl: { [i]: 'ok' } }), A.vars({ balls: b, cost: c })); b += +s[i]; c += b; } } A.step('Both directions are added.', A.arr('Result', R));
}
A.scenario('Three balls', '"001011"', () => run('001011'));
A.scenario('Balls on the left', '"1100"', () => run('1100'));
""",
        ),
    ],
)
