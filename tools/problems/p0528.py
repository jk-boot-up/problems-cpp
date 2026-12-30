"""528. Random Pick with Weight"""

PROBLEM = dict(
    num=528,
    slug='random-pick-with-weight',
    title='Random Pick with Weight',
    diff='Medium',
    topic='Randomized',
    spec=r"""
Given positive weights `w`, implement `pickIndex()` so that index `i` is returned with probability `w[i] / sum(w)`.

**Example**
```
w = [1]    → always 0
w = [1,3]  → 0 about 25% of the time, 1 about 75%
```

**Constraints**
* `1 <= w.length <= 10^4`, `1 <= w[i] <= 10^5`, up to `10^4` picks
""",
    test=r"""
TEST(examples) {
    expectEqual(0, RandomPickWithWeight({1}).pickIndex());
    RandomPickWithWeight solution({1, 3, 6}, std::mt19937(7));
    std::vector<int> seen(3);
    for (int i = 0; i < 100'000; ++i) ++seen[solution.pickIndex()];
    expectNear(10'000, seen[0], 700);
    expectNear(30'000, seen[1], 1000);
    expectNear(60'000, seen[2], 1000);
}
""",
    versions=[
        dict(
            name='Subtract weights one by one',
            idea='Draw a random number below the total and walk through the weights, subtracting until it runs out.',
            approach=r"""
**Linear walk.** Draw `r` in `0..total-1`. If `r < w[0]`, return 0; otherwise subtract `w[0]` and try the next index. No extra array is needed.

* Time: **O(n)** — per pick.
* Space: **O(1)** — only the total.
""",
            code=r"""
class RandomPickWithWeight {
    std::vector<int> w;
    std::mt19937 random;
    int total;

public:
    explicit RandomPickWithWeight(const std::vector<int>& w, std::mt19937 random = std::mt19937(std::random_device{}()))
        : w(w), random(random), total(std::accumulate(w.begin(), w.end(), 0)) {}

    int pickIndex() {
        int r = std::uniform_int_distribution<int>(0, total - 1)(random), i = 0;
        while (r >= w[i]) r -= w[i++];
        return i;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(w, r) {
  const total = w.reduce((a, b) => a + b); A.step(`The weights add up to ${total}. Draw r from 0 to ${total - 1}: r = ${r}.`, A.arr('w', w), A.vars({ r }));
  let i = 0; while (r >= w[i]) { A.step(`r = ${r} is not below ${w[i]}. Subtract it and move on.`, A.arr('w', w, { hl: { [i]: 'bad' } }), A.vars({ r: r - w[i] })); r -= w[i++]; }
  A.step(`r = ${r} is below ${w[i]}: stop here.`, A.arr('w', w, { hl: { [i]: 'ok' } }), A.vars({ r })); A.step(`Return index ${i}.`, A.text('Picked', i, 'ok'));
}
A.scenario('Lands in the last segment', 'w = [1,3,6], r = 7', () => run([1, 3, 6], 7));
A.scenario('Lands in the first', 'w = [2,5], r = 1', () => run([2, 5], 1));
""",
        ),
        dict(
            name='Prefix sums and binary search',
            idea='Lay the weights end to end on a line, throw a random dart, and binary search for the segment it hits.',
            approach=r"""
**Darts on a number line.** With prefix sums, index `i` owns the numbers from `prefix[i-1] + 1` to `prefix[i]`, exactly `w[i]` of them. Draw a
uniform number in `1..total` and find the first prefix that is at least that number with binary search.

* Time: **O(log n)** — per pick, after an O(n) setup.
* Space: **O(n)** — the prefix sums.
""",
            code=r"""
class RandomPickWithWeight {
    std::vector<int> prefix;
    std::mt19937 random;

public:
    explicit RandomPickWithWeight(const std::vector<int>& w, std::mt19937 random = std::mt19937(std::random_device{}()))
        : prefix(w.size()), random(random) {
        std::partial_sum(w.begin(), w.end(), prefix.begin());
    }

    int pickIndex() {
        int dart = std::uniform_int_distribution<int>(1, prefix.back())(random), lo = 0, hi = std::ssize(prefix) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (prefix[mid] < dart) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(w, darts) {
  const pre = []; w.reduce((s, x) => (pre.push(s + x), s + x), 0); const total = pre.at(-1), line = w.flatMap((x, i) => new Array(x).fill(i));
  A.step(`Lay the weights on a line of length ${total}. Index i owns w[i] slots.`, A.arr('weights', w), A.arr('line (owner of each slot)', line, { noIdx: true }), A.arr('prefix sums', pre));
  for (const d of darts) {
    let lo = 0, hi = w.length - 1; A.step(`A dart lands on ${d}. Find the first prefix sum that is at least ${d}.`, A.arr('line (owner of each slot)', line, { noIdx: true, hl: { [d - 1]: 'cur' } }), A.arr('prefix sums', pre, { range: [lo, hi] }));
    while (lo < hi) { const m = (lo + hi) >> 1, r = pre[m] < d; A.step(`prefix[${m}] = ${pre[m]} is ${r ? 'too small, go right' : 'big enough, go left'}.`, A.arr('prefix sums', pre, { range: [lo, hi], hl: { [m]: 'cur' } })); if (r) lo = m + 1; else hi = m; }
    A.step(`Return index ${lo}. Its chance is ${w[lo]} out of ${total}.`, A.arr('prefix sums', pre, { hl: { [lo]: 'ok' } }), A.text('Picked', lo, 'ok'));
  }
}
A.scenario('Three weights', 'w = [1,3,6]', () => run([1, 3, 6], [3, 8]));
A.scenario('Two weights', 'w = [1,3]', () => run([1, 3], [1, 4]));
""",
        ),
    ],
)
