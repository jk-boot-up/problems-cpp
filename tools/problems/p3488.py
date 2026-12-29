"""3488. Closest Equal Element Queries"""

PROBLEM = dict(
    num=3488,
    slug='closest-equal-element-queries',
    title='Closest Equal Element Queries',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
`nums` is circular. For each query index `q`, return the smallest distance to another index with the same value, or `-1` if there is none.

**Example**
```
[1,3,1,4,1,3,2], queries [0,3,5] → [2,-1,3]
[1,2,3,4], queries [0,1,2,3]     → [-1,-1,-1,-1]
```

**Constraints**
* up to `10^5` numbers and queries
""",
    test=r"""
static ClosestEqualElement solution;

TEST(examples) {
    expectEqual({2, -1, 3}, solution.solveQueries({1, 3, 1, 4, 1, 3, 2}, {0, 3, 5}));
    expectEqual({-1, -1, -1, -1}, solution.solveQueries({1, 2, 3, 4}, {0, 1, 2, 3}));
    expectEqual({1, 1}, solution.solveQueries({6, 6}, {0, 1}));
    expectEqual({1}, solution.solveQueries({5, 2, 3, 5}, {3}));
}
""",
    versions=[
        dict(
            name='Search outwards',
            idea='From each query index, look at distance 1, 2, 3, … on both sides.',
            approach=r"""
**Brute force.** Half a round is enough, because then both sides meet.

* Time: **O(q · n)** — up to `n / 2` steps per query.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class ClosestEqualElement {
public:
    std::vector<int> solveQueries(const std::vector<int>& nums, const std::vector<int>& queries) {
        int n = std::ssize(nums);
        std::vector<int> out;
        for (int q : queries) {
            int d = 1;
            while (2 * d <= n && nums[(q + d) % n] != nums[q] && nums[(q - d + n) % n] != nums[q]) ++d;
            out.push_back(2 * d <= n ? d : -1);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, Q) {
  const n = a.length, R = []; A.step(`Queries: ${Q.join(', ')}.`, A.arr('nums', a)); for (const q of Q) { let d = 1, f = false; for (; 2 * d <= n; d++) { const i = (q + d) % n, j = (q - d + n) % n; f = a[i] === a[q] || a[j] === a[q]; A.step(`Query ${q}, distance ${d}: ${a[j]} on the left, ${a[i]} on the right.`, A.arr('nums', a, { hl: { [i]: a[i] === a[q] ? 'ok' : 'sel', [j]: a[j] === a[q] ? 'ok' : 'sel', [q]: 'cur' } }), A.arr('answers', R)); if (f) break; } R.push(f ? d : -1); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Several equal values', '7 numbers', () => run([1, 3, 1, 4, 1, 3, 2], [0, 3, 5]));
""",
        ),
        dict(
            name='Two rounds in each direction',
            idea='Walk around the circle twice and remember where each value was seen last.',
            approach=r"""
**Last occurrence.** Going through `2n` positions, the previous position with the same value is known from a map. Its distance counts for both indices, as the closest one before and after. If the distance is `n`, it is the same element again, so there is no other one.

* Time: **O(n + q)** — two rounds, then one lookup per query.
* Space: **O(n)** — map and distances.
""",
            code=r"""
class ClosestEqualElement {
public:
    std::vector<int> solveQueries(const std::vector<int>& nums, const std::vector<int>& queries) {
        int n = std::ssize(nums);
        std::vector<int> distance(n, n);
        MyHashMap<int, int> last;
        for (int i = 0; i < 2 * n; ++i) {
            std::optional<int> before = last.get(nums[i % n]);
            last[nums[i % n]] = i;
            if (!before) continue;
            distance[i % n] = std::min(distance[i % n], i - *before);
            distance[*before % n] = std::min(distance[*before % n], i - *before);
        }
        std::vector<int> out;
        for (int q : queries) out.push_back(distance[q] == n ? -1 : distance[q]);
        return out;
    }
};
""",
            trace=r"""
function run(a, Q) {
  const n = a.length, D = a.map(() => n), M = {}; A.step(`Distance ${n} means: only the element itself.`, A.arr('nums', a), A.arr('distance', D)); for (let i = 0; i < 2 * n; i++) { const x = a[i % n], b = M[x]; M[x] = i; if (b !== undefined) { D[i % n] = Math.min(D[i % n], i - b); D[b % n] = Math.min(D[b % n], i - b); } A.step(`Position ${i}${i >= n ? ` is index ${i % n}` : ''}: ${x} was ${b === undefined ? 'not seen yet' : `last at ${b}, distance ${i - b}`}.`, A.arr('nums', a, { hl: { [b === undefined ? -1 : b % n]: 'ok', [i % n]: 'cur' } }), A.arr('distance', D, { hl: { [i % n]: 'cur' } }), A.map('last position', M, { hl: x })); } const R = Q.map(q => (D[q] === n ? -1 : D[q])); A.step(`Answer the queries ${Q.join(', ')}.`, A.arr('distance', D, { hl: Object.fromEntries(Q.map(q => [q, D[q] === n ? 'bad' : 'ok'])) }), A.arr('Result', R));
}
A.scenario('Several equal values', '7 numbers', () => run([1, 3, 1, 4, 1, 3, 2], [0, 3, 5]));
A.scenario('Closest one across the border', '4 numbers', () => run([5, 2, 3, 5], [3, 1]));
""",
        ),
    ],
)
