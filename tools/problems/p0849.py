"""849. Maximize Distance to Closest Person"""

PROBLEM = dict(
    num=849,
    slug='maximize-distance-to-closest-person',
    title='Maximize Distance to Closest Person',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`seats[i]` is 1 if taken, 0 if empty. At least one seat is taken and one is empty. Choose an empty seat with the largest distance to the closest person and return that distance.

**Example**
```
[1,0,0,0,1,0,1] → 2
[1,0,0,0]       → 3
[0,1]           → 1
```

**Constraints**
* `2 <= seats.length <= 2 * 10^4`
""",
    test=r"""
static MaximizeDistance solution;

TEST(examples) {
    expectEqual(2, solution.maxDistToClosest({1, 0, 0, 0, 1, 0, 1}));
    expectEqual(3, solution.maxDistToClosest({1, 0, 0, 0}));
    expectEqual(1, solution.maxDistToClosest({0, 1}));
    expectEqual(3, solution.maxDistToClosest({0, 0, 0, 1, 0, 0, 1}));
}
""",
    versions=[
        dict(
            name='Distance from both sides',
            idea='Fill the distance to the nearest person on the left and on the right for every seat.',
            approach=r"""
**Two arrays.** One pass from the left and one from the right compute the distance to the nearest person on each side. For an empty seat the smaller one counts; the answer is the largest of these.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class MaximizeDistance {
public:
    int maxDistToClosest(const std::vector<int>& seats) {
        int n = std::ssize(seats), best = 0;
        std::vector<int> left(n);
        std::vector<int> right(n);
        for (int i = 0; i < n; ++i) left[i] = seats[i] == 1 ? 0 : i == 0 ? n : left[i - 1] + 1;
        for (int i = n - 1; i >= 0; --i) right[i] = seats[i] == 1 ? 0 : i == n - 1 ? n : right[i + 1] + 1;
        for (int i = 0; i < n; ++i) best = std::max(best, std::min(left[i], right[i]));
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const n = s.length, L = [], R = new Array(n); A.step('How far is the nearest person on each side?', A.arr('seats', s)); s.forEach((x, i) => (L[i] = x ? 0 : i ? L[i - 1] + 1 : n)); A.step(`From the left. ${n} or more means nobody is on that side.`, A.arr('seats', s), A.arr('left', L)); for (let i = n - 1; i >= 0; i--) R[i] = s[i] ? 0 : i < n - 1 ? R[i + 1] + 1 : n; A.step('From the right.', A.arr('seats', s), A.arr('left', L), A.arr('right', R));
  const m = L.map((x, i) => Math.min(x, R[i])), b = Math.max(...m); A.step('The closer side counts.', A.arr('left', L), A.arr('right', R), A.arr('closest', m)); A.step(`Best seat: ${m.indexOf(b)} with distance ${b}.`, A.arr('closest', m, { hl: { [m.indexOf(b)]: 'ok' } }), A.text('Result', b, 'ok'));
}
A.scenario('Middle of a gap', '[1,0,0,0,1,0,1]', () => run([1, 0, 0, 0, 1, 0, 1]));
""",
        ),
        dict(
            name='Measure the gaps',
            idea='Inside a gap sit in the middle; at either end of the row sit at the very edge.',
            approach=r"""
**Three kinds of gap.** Between two people at `a` and `b`, the middle seat has distance `(b - a) / 2`. Before the first person the distance is their index, and after the last person it is the number of seats to the end. Take the largest.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaximizeDistance {
public:
    int maxDistToClosest(const std::vector<int>& seats) {
        int last = -1, best = 0;
        for (int i = 0; i < std::ssize(seats); ++i) {
            if (seats[i] == 0) continue;
            best = last < 0 ? i : std::max(best, (i - last) / 2);
            last = i;
        }
        return std::max(best, static_cast<int>(seats.size()) - 1 - last);
    }
};
""",
            trace=r"""
function run(s) {
  let l = -1, b = 0; const P = Object.fromEntries(s.flatMap((x, i) => (x ? [[i, 'sel']] : []))); A.step('Find the taken seats and measure the gaps between them.', A.arr('seats', s, { hl: P }));
  s.forEach((x, i) => { if (!x) return; const d = l < 0 ? i : (i - l) >> 1; b = Math.max(b, d); A.step(l < 0 ? `First person at ${i}: sitting at the left edge gives distance ${d}.` : `Gap from ${l} to ${i}: the middle has distance ${d}.`, A.arr('seats', s, { range: [Math.max(l, 0), i], hl: { ...P, [l < 0 ? 0 : l + d]: l < 0 && !i ? 'sel' : d ? 'ok' : 'sel' } }), A.vars({ best: b })); l = i; });
  const d = s.length - 1 - l; b = Math.max(b, d); A.step(`After the last person: distance ${d} at the right edge.`, A.arr('seats', s, { range: [l, s.length - 1], hl: P }), A.vars({ best: b })); A.step(`Best distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Middle of a gap', '[1,0,0,0,1,0,1]', () => run([1, 0, 0, 0, 1, 0, 1]));
A.scenario('Right edge', '[1,0,0,1,0,0,0]', () => run([1, 0, 0, 1, 0, 0, 0]));
""",
        ),
    ],
)
