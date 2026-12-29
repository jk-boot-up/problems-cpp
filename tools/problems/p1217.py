"""1217. Minimum Cost to Move Chips to The Same Position"""

PROBLEM = dict(
    num=1217,
    slug='minimum-cost-to-move-chips-to-the-same-position',
    title='Minimum Cost to Move Chips to The Same Position',
    diff='Easy',
    topic='Math',
    spec=r"""
Moving a chip by 2 costs 0, moving it by 1 costs 1. Return the lowest cost to bring all chips to one position.

**Example**
```
[1,2,3]        → 1
[2,2,2,3,3]    → 2
[1,1000000000] → 1
```

**Constraints**
* `1 <= position.length <= 100`, positions up to `10^9`
""",
    test=r"""
static MoveChips solution;

TEST(examples) {
    expectEqual(1, solution.minCostToMoveChips({1, 2, 3}));
    expectEqual(2, solution.minCostToMoveChips({2, 2, 2, 3, 3}));
    expectEqual(1, solution.minCostToMoveChips({1, 1000000000}));
    expectEqual(0, solution.minCostToMoveChips({4, 8}));
}
""",
    versions=[
        dict(
            name='Try each position as target',
            idea='Compute the cost of moving all chips to the place of each chip.',
            approach=r"""
**Direct from the rules.** An odd distance costs 1, an even one nothing. The target can always be the position of some chip.

* Time: **O(n²)** — `n` targets, `n` chips each.
* Space: **O(1)**
""",
            code=r"""
class MoveChips {
public:
    int minCostToMoveChips(const std::vector<int>& position) {
        int best = std::ssize(position);
        for (int target : position) {
            int cost = 0;
            for (int p : position) cost += std::abs(p - target) % 2;
            best = std::min(best, cost);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(p) {
  let b = p.length; A.step('Every chip position is a possible target.', A.arr('position', p)); p.forEach((t, i) => { const c = p.map(x => Math.abs(x - t) % 2), s = c.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Target ${t}: cost ${s}.`, A.arr('position', p, { hl: { [i]: 'cur' } }), A.arr('cost per chip', c, { hl: Object.fromEntries(c.map((x, j) => [j, x ? 'bad' : 'ok'])) }), A.vars({ best: b })); }); A.step(`Lowest cost: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two odd chips', '[2,2,2,3,3]', () => run([2, 2, 2, 3, 3]));
""",
        ),
        dict(
            name='Count odd and even',
            idea='Moves by 2 are free, so only the parity of a position matters.',
            approach=r"""
**Two piles.** All chips on even positions can gather for free, and so can the odd ones. Then the smaller pile moves by 1.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MoveChips {
public:
    int minCostToMoveChips(const std::vector<int>& position) {
        int odd = 0;
        for (int p : position) odd += p % 2;
        return std::min(odd, static_cast<int>(position.size()) - odd);
    }
};
""",
            trace=r"""
function run(p) {
  let o = 0, e = 0; A.step('Moves by 2 are free.', A.arr('position', p)); p.forEach((x, i) => { x % 2 ? o++ : e++; A.step(`Position ${x} is ${x % 2 ? 'odd' : 'even'}.`, A.arr('position', p, { hl: { [i]: x % 2 ? 'alt' : 'ok' } }), A.vars({ odd: o, even: e })); }); A.step(`Gather both piles for free, then move the smaller one: ${Math.min(o, e)}.`, A.vars({ odd: o, even: e }), A.text('Result', Math.min(o, e), 'ok'));
}
A.scenario('Two odd chips', '[2,2,2,3,3]', () => run([2, 2, 2, 3, 3]));
A.scenario('Far apart', '[1,7,10,1000]', () => run([1, 7, 10, 1000]));
""",
        ),
    ],
)
