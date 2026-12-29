"""1696. Jump Game VI"""

PROBLEM = dict(
    num=1696,
    slug='jump-game-vi',
    title='Jump Game VI',
    diff='Medium',
    topic='Queue',
    spec=r"""
Start at index 0 and jump at most `k` steps forward each time until the last index. The score is the sum of all visited numbers. Return the largest score.

**Example**
```
[1,-1,-2,4,-7,3], k = 2 → 7   (1, -1, 4, 3)
[10,-5,-2,4,0,3], k = 3 → 17
```

**Constraints**
* `1 <= nums.length, k <= 10^5`
""",
    test=r"""
static JumpGameSix solution;

TEST(examples) {
    expectEqual(7, solution.maxResult({1, -1, -2, 4, -7, 3}, 2));
    expectEqual(17, solution.maxResult({10, -5, -2, 4, 0, 3}, 3));
    expectEqual(0, solution.maxResult({1, -5, -20, 4, -1, 3, -6, -3}, 2));
    expectEqual(-5, solution.maxResult({-5}, 9));
}
""",
    versions=[
        dict(
            name='Plain DP',
            idea='Look at all k positions before each index.',
            approach=r"""
**Direct recurrence.** For each index, scan the reachable positions before it for the best score.

* Time: **O(n · k)** — `k` candidates per index.
* Space: **O(n)** — the scores.
""",
            code=r"""
class JumpGameSix {
public:
    int maxResult(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> score(n);
        score[0] = nums[0];
        for (int i = 1; i < n; ++i) {
            int best = INT_MIN;
            for (int j = std::max(0, i - k); j < i; ++j) best = std::max(best, score[j]);
            score[i] = nums[i] + best;
        }
        return score[n - 1];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const s = [a[0]]; A.step(`Start with ${a[0]}.`, A.arr('nums', a), A.arr('score', s)); for (let i = 1; i < a.length; i++) { const f = Math.max(0, i - k), b = Math.max(...s.slice(f)); s.push(a[i] + b); A.step(`Index ${i}: the best score among ${f} to ${i - 1} is ${b}, plus ${a[i]} makes ${s[i]}.`, A.arr('nums', a, { range: [f, i - 1], hl: { [i]: 'cur' } }), A.arr('score', s, { hl: { [s.lastIndexOf(b, i - 1)]: 'ok' } })); } A.step(`Largest score: ${s.at(-1)}.`, A.text('Result', s.at(-1), 'ok'));
}
A.scenario('Avoid large losses', 'k = 2', () => run([1, -1, -2, 4, -7, 3], 2));
""",
        ),
        dict(
            name='Max-heap',
            idea='Take the best score from a heap and throw away tops that are out of reach.',
            approach=r"""
**Lazy deletion.** The heap may contain old indices. Remove them only when they are on top; the first reachable top is the maximum.

* Time: **O(n log n)** — each index is added and removed at most once.
* Space: **O(n)** — the heap.
""",
            code=r"""
class JumpGameSix {
public:
    int maxResult(const std::vector<int>& nums, int k) {
        auto bestOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(bestOrder)> best(bestOrder);
        int score = nums[0];
        best.push({score, 0});
        for (int i = 1; i < std::ssize(nums); ++i) {
            while (best.top()[1] < i - k) best.pop();
            score = best.top()[0] + nums[i];
            best.push({score, i});
        }
        return score;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  let h = [[a[0], 0]], s = a[0]; const V = () => A.arr('heap: score (index)', h.map(x => `${x[0]} (${x[1]})`), { noIdx: true, hl: { 0: 'ok' } }); A.step(`Start with ${s}.`, A.arr('nums', a, { hl: { 0: 'cur' } }), V()); for (let i = 1; i < a.length; i++) { const o = []; while (h[0][1] < i - k) o.push(h.shift()[1]); const t = h[0]; s = t[0] + a[i]; h.push([s, i]); h.sort((x, y) => y[0] - x[0]); A.step(`${o.length ? `Remove index ${o.join(', ')}, out of reach. ` : ''}Index ${i}: ${t[0]} + ${a[i]} = ${s}.`, A.arr('nums', a, { hl: { [t[1]]: 'ok', [i]: 'cur' } }), V()); } A.step(`Largest score: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Avoid large losses', 'k = 2', () => run([1, -1, -2, 4, -7, 3], 2));
""",
        ),
        dict(
            name='Monotonic deque',
            idea='Keep the best scores of the last k positions in a deque; the front is always the maximum.',
            approach=r"""
**DP with a sliding maximum.** `score[i] = nums[i] + max(score[i - k .. i - 1])`. A deque holds indices with falling scores. Drop the front when it is out of reach, and drop scores at the back that are not better than the new one: they can never be the maximum again.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(n)** — scores; the deque holds up to `k` indices.
""",
            code=r"""
class JumpGameSix {
public:
    int maxResult(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> score(n);
        std::deque<int> best;
        for (int i = 0; i < n; ++i) {
            if (!best.empty() && best.front() < i - k) best.pop_front();
            score[i] = nums[i] + (best.empty() ? 0 : score[best.front()]);
            while (!best.empty() && score[best.back()] <= score[i]) best.pop_back();
            best.push_back(i);
        }
        return score[n - 1];
    }
};
""",
            trace=r"""
function run(a, k) {
  const s = [], q = []; A.step(`Each position uses the best of the last ${k} scores.`, A.arr('nums', a)); a.forEach((x, i) => { let o = -1; if (q.length && q[0] < i - k) o = q.shift(); const f = q[0]; s.push(x + (q.length ? s[f] : 0)); const v = s[i]; const d = []; while (q.length && s[q.at(-1)] <= v) d.push(q.pop()); q.push(i); A.step(`${o >= 0 ? `Index ${o} is out of reach. ` : ''}${f === undefined ? `Start with ${v}` : `Best reachable is index ${f} with ${s[f]}: ${s[f]} + ${x} = ${v}`}.${d.length ? ` It beats index ${d.join(', ')} in the deque.` : ''}`, A.arr('nums', a, { hl: { [i]: 'cur', ...(f === undefined ? {} : { [f]: 'ok' }) } }), A.arr('score', s), A.arr('deque: index (score)', q.map(j => `${j} (${s[j]})`), { noIdx: true })); }); A.step(`Largest score: ${s.at(-1)}.`, A.text('Result', s.at(-1), 'ok'));
}
A.scenario('Avoid large losses', 'k = 2', () => run([1, -1, -2, 4, -7, 3], 2));
A.scenario('Longer jumps', 'k = 3', () => run([10, -5, -2, 4, 0, 3], 3));
""",
        ),
    ],
)
