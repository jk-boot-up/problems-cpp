"""740. Delete and Earn"""

PROBLEM = dict(
    num=740,
    slug='delete-and-earn',
    title='Delete and Earn',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Pick a number `x` from `nums` to earn `x` points; then all numbers equal to `x - 1` and `x + 1` are deleted. Repeat. Return the maximum points.

**Example**
```
[3,4,2]        → 6
[2,2,3,3,3,4]  → 9
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i] <= 10^4`
""",
    test=r"""
static DeleteAndEarn solution;

TEST(examples) {
    expectEqual(6, solution.deleteAndEarn({3, 4, 2}));
    expectEqual(9, solution.deleteAndEarn({2, 2, 3, 3, 3, 4}));
    expectEqual(18, solution.deleteAndEarn({1, 1, 1, 2, 4, 5, 5, 5, 6}));
    expectEqual(1, solution.deleteAndEarn({1}));
}
""",
    versions=[
        dict(
            name='Take or skip each value recursively',
            idea='Go through the distinct values; taking one skips the next if it is a neighbour.',
            approach=r"""
**Two choices per value.** Sort the distinct values. From position `i`, either skip it, or take all its copies and jump over the following value if it is `+1`.

* Time: **O(2^d)** — `d` distinct values without a cache.
* Space: **O(d)** — recursion depth.
""",
            code=r"""
class DeleteAndEarn {
public:
    int deleteAndEarn(const std::vector<int>& nums) {
        std::map<int, int> sums;
        for (int x : nums) sums[x] += x;
        std::vector<std::pair<int, int>> points(sums.begin(), sums.end());  // value, points; sorted by value
        return best(points, 0);
    }

private:
    int best(const std::vector<std::pair<int, int>>& points, int i) {
        if (i >= std::ssize(points)) return 0;
        bool neighbour = i + 1 < std::ssize(points) && points[i + 1].first == points[i].first + 1;
        int take = points[i].second + best(points, neighbour ? i + 2 : i + 1);
        return std::max(take, best(points, i + 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  const m = {}; a.forEach(x => (m[x] = (m[x] || 0) + x)); const v = Object.keys(m).map(Number); let calls = 0; A.step('Distinct values and what all their copies are worth.', A.arr('values', v), A.arr('points', v.map(x => m[x])));
  const f = i => { calls++; if (i >= v.length) return 0; const t = m[v[i]] + f(v[i + 1] === v[i] + 1 ? i + 2 : i + 1), s = f(i + 1); A.step(`From value ${v[i]}: take ${t}, skip ${s}.`, A.arr('values', v, { range: [i, v.length - 1], hl: { [i]: t >= s ? 'ok' : 'bad' } }), A.vars({ calls })); return Math.max(t, s); };
  const r = f(0); A.step(`Maximum points: ${r}, after ${calls} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Middle value wins', '[2,2,3,3,3,4]', () => run([2, 2, 3, 3, 3, 4]));
""",
        ),
        dict(
            name='House robber over values',
            idea='Taking a value forbids its two neighbours, so sum equal numbers and solve it like House Robber.',
            approach=r"""
**All copies or none.** Once `x` is taken, its neighbours are gone, so all copies of `x` can be taken too: worth `x · count(x)`. Neighbouring values exclude each other, like neighbouring houses. Keep the
best with and without the previous value.

* Time: **O(n + M)** — `M` is the largest value.
* Space: **O(M)** — points per value.
""",
            code=r"""
class DeleteAndEarn {
public:
    int deleteAndEarn(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> points(max + 1);
        for (int x : nums) points[x] += x;
        int skip = 0, best = 0;  // best without the previous value, best overall
        for (int p : points) {
            int take = skip + p;
            skip = best;
            best = std::max(best, take);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const M = Math.max(...a), p = new Array(M + 1).fill(0); a.forEach(x => (p[x] += x)); A.step('Add up the points of equal numbers.', A.arr('nums', a), A.arr('points per value', p)); let skip = 0, best = 0;
  for (let v = 1; v <= M; v++) { const t = skip + p[v], o = best; best = Math.max(best, t); A.step(`Value ${v}: take it for ${skip} + ${p[v]} = ${t}, or keep ${o}. Best: ${best}.`, A.arr('points per value', p, { hl: { [v]: t > o ? 'ok' : 'bad', [v - 1]: 'sel' } }), A.vars({ take: t, skip: o, best })); skip = o; }
  A.step(`Maximum points: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Middle value wins', '[2,2,3,3,3,4]', () => run([2, 2, 3, 3, 3, 4]));
A.scenario('Outer values win', '[3,4,2]', () => run([3, 4, 2]));
""",
        ),
    ],
)
