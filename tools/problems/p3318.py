"""3318. Find X-Sum of All K-Long Subarrays I"""

PROBLEM = dict(
    num=3318,
    slug='find-x-sum-of-all-k-long-subarrays-i',
    title='Find X-Sum of All K-Long Subarrays I',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
For the x-sum of an array, keep only all occurrences of its `x` most frequent values (for equal counts, the larger value is more important) and add them up. Return the x-sum of every subarray of length `k`.

**Example**
```
[1,1,2,2,3,4,2,3], k = 6, x = 2 → [6,10,12]
[3,8,7,8,7,5], k = 2, x = 2     → [11,15,15,15,12]
```

**Constraints**
* `1 <= n <= 50`, values up to `50`, `1 <= x <= k <= n`
""",
    test=r"""
static WindowXSum solution;

TEST(examples) {
    expectEqual({6, 10, 12}, solution.findXSum({1, 1, 2, 2, 3, 4, 2, 3}, 6, 2));
    expectEqual({11, 15, 15, 15, 12}, solution.findXSum({3, 8, 7, 8, 7, 5}, 2, 2));
    expectEqual({5}, solution.findXSum({5}, 1, 1));
    expectEqual({4, 3, 5}, solution.findXSum({2, 2, 1, 3, 5}, 3, 1));
}
""",
    versions=[
        dict(
            name='Count every window',
            idea='Count and sort the values of each window from the beginning.',
            approach=r"""
**Direct simulation.** Values are at most 50, so an array counts them. Then take the most important value `x` times.

* Time: **O(n · (k + 50 · x))** — each window is counted, and the maximum is searched `x` times.
* Space: **O(1)** — 51 counters per window.
""",
            code=r"""
class WindowXSum {
public:
    std::vector<int> findXSum(const std::vector<int>& nums, int k, int x) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        for (int start = 0; start < std::ssize(out); ++start) {
            std::vector<int> count(51);
            for (int i = start; i < start + k; ++i) ++count[nums[i]];
            for (int taken = 0; taken < x; ++taken) {
                int best = 0;
                for (int v = 1; v <= 50; ++v)
                    if (count[v] >= count[best]) best = v;
                out[start] += count[best] * best;
                count[best] = 0;
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k, x) {
  const R = []; A.step(`Windows of length ${k}, the ${x} most important value${x > 1 ? 's' : ''} count.`, A.arr('nums', a)); for (let s = 0; s + k <= a.length; s++) { const C = {}; a.slice(s, s + k).forEach(v => (C[v] = (C[v] || 0) + 1)); A.step(`Count the window from ${s}.`, A.arr('nums', a, { range: [s, s + k - 1] }), A.map('count', C)); const P = Object.entries(C).map(([v, c]) => [c, +v]).sort((p, q) => q[0] - p[0] || q[1] - p[1]).slice(0, x), t = P.reduce((p, [c, v]) => p + c * v, 0); R.push(t); A.step(`Take ${P.map(([c, v]) => `${c} × ${v}`).join(' + ')} = ${t}.`, A.arr('nums', a, { range: [s, s + k - 1], hl: Object.fromEntries(a.flatMap((v, i) => (i >= s && i < s + k && P.some(p => p[1] === v) ? [[i, 'ok']] : []))) }), A.arr('answers', R)); } A.step('All windows.', A.arr('Result', R));
}
A.scenario('Two values count', 'k = 6, x = 2', () => run([1, 1, 2, 2, 3, 4, 2, 3], 6, 2));
""",
        ),
        dict(
            name='Two sorted sets',
            idea='One set holds the x most important values with their sum, the other one holds the rest.',
            approach=r"""
**Update instead of recounting.** When the window moves, only the counts of two values change. Remove the pair (count, value) from its set, put it back with the new count, and repair the border: the top set has at most `x` pairs, and none in the other set is more important. The sum of the top set is kept up to date. This also works for the large version of the problem.

* Time: **O(n log k)** — a constant number of set operations per step.
* Space: **O(k)** — the pairs of one window.
""",
            code=r"""
class WindowXSum {
    using Entry = std::pair<int, int>;  // count, value

    std::set<Entry> top, rest;  // the x strongest entries, and all others
    int sum = 0, x = 0;

public:
    std::vector<int> findXSum(const std::vector<int>& nums, int k, int x) {
        this->x = x;
        top.clear();
        rest.clear();
        sum = 0;
        MyHashMap<int, int> count;
        std::vector<int> out(nums.size() - k + 1);
        for (int i = 0; i < std::ssize(nums); ++i) {
            change(count, nums[i], 1);
            if (i >= k) change(count, nums[i - k], -1);
            if (i >= k - 1) out[i - k + 1] = sum;
        }
        return out;
    }

private:
    void change(MyHashMap<int, int>& count, int value, int by) {
        int old = count.getOrDefault(value, 0);
        if (top.erase({old, value}) > 0) sum -= old * value;
        else rest.erase({old, value});
        count[value] = old + by;
        if (old + by > 0) rest.insert({old + by, value});
        if (std::ssize(top) < x && !rest.empty()) raise();
        if (!rest.empty() && *rest.rbegin() > *top.begin()) {
            Entry weakest = *top.begin();
            top.erase(top.begin());
            sum -= weakest.first * weakest.second;
            raise();
            rest.insert(weakest);
        }
    }

    /** Moves the strongest entry of rest to top. */
    void raise() {
        Entry best = *rest.rbegin();
        rest.erase(std::prev(rest.end()));
        sum += best.first * best.second;
        top.insert(best);
    }
};
""",
            trace=r"""
function run(a, k, x) {
  const C = {}, R = []; const V = () => { const P = Object.entries(C).filter(e => e[1]).map(([v, c]) => [c, +v]).sort((p, q) => q[0] - p[0] || q[1] - p[1]); return [P.slice(0, x), P.slice(x)]; }, F = P => P.map(([c, v]) => `${c} × ${v}`); A.step(`Windows of length ${k}, the ${x} most important value${x > 1 ? 's' : ''} count.`, A.arr('nums', a)); a.forEach((v, i) => { C[v] = (C[v] || 0) + 1; if (i >= k) C[a[i - k]]--; const [t, r] = V(), s = t.reduce((p, [c, w]) => p + c * w, 0), f = i >= k - 1; if (f) R.push(s); A.step(`${v} enters${i >= k ? `, ${a[i - k]} leaves` : ''}. ${f ? `x-sum ${s}` : 'The window is not full yet'}.`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i], hl: { [i]: 'ok', [i >= k ? i - k : -1]: 'bad' } }), A.arr('top set', F(t), { noIdx: true, hl: Object.fromEntries(t.map((_, j) => [j, 'ok'])) }), A.arr('other set', F(r), { noIdx: true }), A.vars({ sum: s })); }); A.step('All windows.', A.arr('Result', R));
}
A.scenario('Two values count', 'k = 6, x = 2', () => run([1, 1, 2, 2, 3, 4, 2, 3], 6, 2));
A.scenario('Only one value counts', 'k = 3, x = 1', () => run([2, 2, 1, 3, 5], 3, 1));
""",
        ),
    ],
)
