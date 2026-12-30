"""3356. Zero Array Transformation II"""

PROBLEM = dict(
    num=3356,
    slug='zero-array-transformation-ii',
    title='Zero Array Transformation II',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Query `[l, r, v]` allows each number in `l … r` to be reduced by at most `v`, chosen separately per index. Return the smallest `k` for which the first `k` queries can make all numbers 0, or `-1`.

**Example**
```
[2,0,2], [[0,2,1],[0,2,1],[1,1,3]] → 2
[4,3,2,1], [[1,3,2],[0,2,1]]       → -1
```

**Constraints**
* up to `10^5` numbers and queries
""",
    test=r"""
static ZeroArrayTwo solution;

TEST(examples) {
    expectEqual(2, solution.minZeroArray({2, 0, 2}, {{0, 2, 1}, {0, 2, 1}, {1, 1, 3}}));
    expectEqual(-1, solution.minZeroArray({4, 3, 2, 1}, {{1, 3, 2}, {0, 2, 1}}));
    expectEqual(0, solution.minZeroArray({0, 0}, {{0, 1, 1}}));
    expectEqual(3, solution.minZeroArray({0, 8}, {{0, 1, 4}, {0, 0, 5}, {1, 1, 4}}));
}
""",
    versions=[
        dict(
            name='Binary search over k',
            idea='More queries never hurt, so search the smallest k that is sufficient.',
            approach=r"""
**Test with a difference array.** For a fixed `k`, add the first `k` ranges to a difference array and compare its running sum with each number.

* Time: **O((n + q) log q)** — one test per search step.
* Space: **O(n)** — the difference array.
""",
            code=r"""
class ZeroArrayTwo {
public:
    int minZeroArray(const std::vector<int>& nums, const std::vector<std::vector<int>>& queries) {
        int lo = 0, hi = std::ssize(queries);
        if (!enough(nums, queries, hi)) return -1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (enough(nums, queries, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    bool enough(const std::vector<int>& nums, const std::vector<std::vector<int>>& queries, int k) {
        std::vector<long long> change(nums.size() + 1);
        for (int i = 0; i < k; ++i) {
            change[queries[i][0]] += queries[i][2];
            change[queries[i][1] + 1] -= queries[i][2];
        }
        long long active = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            if ((active += change[i]) < nums[i]) return false;
        return true;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, Q) {
  const L = Q.map(q => `${q[0]}–${q[1]}: ${q[2]}`), T = k => a.map((_, i) => Q.slice(0, k).filter(q => q[0] <= i && i <= q[1]).reduce((s, q) => s + q[2], 0)); const S = (k, t) => { const c = T(k), o = c.every((x, i) => x >= a[i]); A.step(`${t} ${k} quer${k === 1 ? 'y' : 'ies'}: ${o ? 'enough' : 'not enough'}.`, A.arr('queries', L, { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'cur'])) }), A.arr('nums', a), A.arr('possible reduction', c, { hl: Object.fromEntries(c.map((x, i) => [i, x >= a[i] ? 'ok' : 'bad'])) })); return o; }; A.step('Search the smallest sufficient number of queries.', A.arr('nums', a), A.arr('queries', L)); let l = 0, h = Q.length; if (!S(h, 'All')) { A.step('Even all queries do not help.', A.vars({ queries: h })); A.step('Not possible.', A.vars({ k: 'none' })); A.step('No answer.', A.text('Result', -1, 'bad')); return; } while (l < h) { const m = (l + h) >> 1; if (S(m, 'Test')) h = m; else l = m + 1; A.step(`The answer is between ${l} and ${h}.`, A.vars({ lo: l, hi: h })); } A.step(`${l} quer${l === 1 ? 'y is' : 'ies are'} enough.`, A.text('Result', l, 'ok'));
}
A.scenario('Two queries are enough', '3 numbers', () => run([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]));
A.scenario('Not possible', '4 numbers', () => run([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]));
""",
        ),
        dict(
            name='Use queries only on demand',
            idea='Go through the array once and take the next query only if the current number is not covered yet.',
            approach=r"""
**Sweep with a difference array.** `active` is the total reduction at the current index. If it is less than the number, add the next query: ranges that ended before are ignored, ranges that already began count at once, and all others are noted in the difference array. The number of used queries only grows, and each one was really necessary.

* Time: **O(n + q)** — each index and query once.
* Space: **O(n)** — the difference array.
""",
            code=r"""
class ZeroArrayTwo {
public:
    int minZeroArray(const std::vector<int>& nums, const std::vector<std::vector<int>>& queries) {
        int n = std::ssize(nums), used = 0;
        long long active = 0;
        std::vector<long long> change(n + 1);
        for (int i = 0; i < n; ++i) {
            active += change[i];
            while (active < nums[i]) {
                if (used == std::ssize(queries)) return -1;
                const std::vector<int>& q = queries[used++];
                if (q[1] < i) continue;
                if (q[0] <= i) active += q[2];
                else change[q[0]] += q[2];
                change[q[1] + 1] -= q[2];
            }
        }
        return used;
    }
};
""",
            trace=r"""
function run(a, Q) {
  const n = a.length, D = new Array(n + 1).fill(0), L = Q.map(q => `${q[0]}–${q[1]}: ${q[2]}`); let c = 0, u = 0; const V = i => [A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('queries', L, { hl: Object.fromEntries([...Array(u).keys()].map(k => [k, 'ok'])) }), A.arr('change', D), A.vars({ active: c, used: u })]; A.step('No query is used yet.', V(-1)); for (let i = 0; i < n; i++) { c += D[i]; A.step(`Index ${i}: ${c} available, ${a[i]} needed.`, V(i)); while (c < a[i]) { if (u === Q.length) { A.step('No query is left.', V(i)); A.step('Not possible.', A.text('Result', -1, 'bad')); return; } const [l, r, v] = Q[u++]; let t; if (r < i) t = 'it ends before this index'; else { if (l <= i) { c += v; t = `${v} more at once`; } else { D[l] += v; t = `it begins only at ${l}`; } D[r + 1] -= v; } A.step(`Use query ${u - 1}: ${t}.`, V(i)); } } A.step(`${u} quer${u === 1 ? 'y is' : 'ies are'} enough.`, A.text('Result', u, 'ok'));
}
A.scenario('Two queries are enough', '3 numbers', () => run([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]));
A.scenario('Not possible', '4 numbers', () => run([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]));
""",
        ),
    ],
)
