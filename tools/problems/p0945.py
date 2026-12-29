"""945. Minimum Increment to Make Array Unique"""

PROBLEM = dict(
    num=945,
    slug='minimum-increment-to-make-array-unique',
    title='Minimum Increment to Make Array Unique',
    diff='Medium',
    topic='Counting',
    spec=r"""
One move increases a number by 1. Return the smallest number of moves until all numbers are different.

**Example**
```
[1,2,2]       → 1
[3,2,1,2,1,7] → 6
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^5`
""",
    test=r"""
static IncrementToUnique solution;

TEST(examples) {
    expectEqual(1, solution.minIncrementForUnique({1, 2, 2}));
    expectEqual(6, solution.minIncrementForUnique({3, 2, 1, 2, 1, 7}));
    expectEqual(0, solution.minIncrementForUnique({5}));
    expectEqual(6, solution.minIncrementForUnique({4, 4, 4, 4}));
}
""",
    versions=[
        dict(
            name='Sort and raise',
            idea='In sorted order, each number must be at least one more than the number before it.',
            approach=r"""
**Greedy.** `next` is the smallest value that is still free. A smaller number is raised to it. Keeping the order never costs more.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class IncrementToUnique {
public:
    int minIncrementForUnique(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int moves = 0, next = 0;
        for (int x : sorted) {
            next = std::max(next, x);
            moves += next - x;
            ++next;
        }
        return moves;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), R = s.map(() => ''); let m = 0, n = 0; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them.', A.arr('sorted', s)); s.forEach((x, i) => { n = Math.max(n, x); m += n - x; R[i] = n; A.step(n > x ? `${x} is raised to ${n}: ${n - x} move${n - x > 1 ? 's' : ''}.` : `${x} can stay.`, A.arr('sorted', s, { hl: { [i]: 'cur' } }), A.arr('unique', R, { hl: { [i]: n > x ? 'alt' : 'ok' } }), A.vars({ moves: m })); n++; }); A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('A free place in between', '[3,2,1,2,1,7]', () => run([3, 2, 1, 2, 1, 7]));
""",
        ),
        dict(
            name='Push the surplus upwards',
            idea='Count each value; everything beyond one copy moves on to the next value.',
            approach=r"""
**Surplus.** Go through the values from small to large. At each value, one copy may stay; all others are carried to the next value, which costs one move each. Behind the largest value, the rest `r` spreads out and costs `1 + 2 + … + (r - 1)` more.

* Time: **O(n + V)** — `V` is the largest value.
* Space: **O(V)** — the counters.
""",
            code=r"""
class IncrementToUnique {
public:
    int minIncrementForUnique(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        for (int x : nums) ++count[x];
        int carried = 0, moves = 0;
        for (int c : count) {
            carried = std::max(0, carried + c - 1);
            moves += carried;
        }
        return moves + carried * (carried - 1) / 2;
    }
};
""",
            trace=r"""
function run(a) {
  const M = Math.max(...a), C = new Array(M + 1).fill(0); a.forEach(x => C[x]++); let k = 0, m = 0; A.step('Count the values.', A.arr('nums', a), A.arr('count', C)); C.forEach((c, v) => { const h = k + c; k = Math.max(0, h - 1); m += k; A.step(h ? `Value ${v}: ${h} number${h > 1 ? 's' : ''} here, one stays${k ? `, ${k} move${k > 1 ? '' : 's'} on` : ''}.` : `Value ${v}: nobody is here.`, A.arr('count', C, { hl: { [v]: k ? 'bad' : 'ok' } }), A.vars({ carried: k, moves: m })); }); const r = m + k * (k - 1) / 2; A.step(k > 1 ? `The last ${k} spread out behind ${M}: ${k * (k - 1) / 2} more.` : 'Behind the largest value, there are no more collisions.', A.vars({ moves: r })); A.step(`${r} moves.`, A.text('Result', r, 'ok'));
}
A.scenario('A free place in between', '[3,2,1,2,1,7]', () => run([3, 2, 1, 2, 1, 7]));
A.scenario('Equal numbers', '[4,4,4,4]', () => run([4, 4, 4, 4]));
""",
        ),
    ],
)
