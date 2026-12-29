"""851. Loud and Rich"""

PROBLEM = dict(
    num=851,
    slug='loud-and-rich',
    title='Loud and Rich',
    diff='Medium',
    topic='Graph DFS',
    spec=r"""
`richer[i] = [a, b]` means person `a` has more money than `b`; `quiet[x]` is how loud `x` is (small is quiet, all values differ). For each person `x`, return the quietest person among all who certainly have at least as much money as `x`.

**Example**
```
richer = [[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]], quiet = [3,2,5,4,6,1,7,0] → [5,5,2,5,4,5,6,7]
```

**Constraints**
* `1 <= n <= 500`, no contradictions
""",
    test=r"""
static LoudAndRich solution;

TEST(examples) {
    expectEqual({5, 5, 2, 5, 4, 5, 6, 7}, solution.loudAndRich({{1, 0}, {2, 1}, {3, 1}, {3, 7}, {4, 3}, {5, 3}, {6, 3}},
                                                               {3, 2, 5, 4, 6, 1, 7, 0}));
    expectEqual({0}, solution.loudAndRich({}, {0}));
    expectEqual({0, 0, 0}, solution.loudAndRich({{0, 1}, {1, 2}}, {0, 1, 2}));
}
""",
    versions=[
        dict(
            name='Topological order',
            idea='Start with the people nobody is richer than and pass the best answer down.',
            approach=r"""
**Push answers to poorer people.** Process everyone after all richer people are done. Each finished person offers their answer to everybody directly poorer.

* Time: **O(n + e)** — each person and relation once.
* Space: **O(n + e)** — neighbour lists and queue.
""",
            code=r"""
class LoudAndRich {
public:
    std::vector<int> loudAndRich(const std::vector<std::vector<int>>& richer, const std::vector<int>& quiet) {
        int n = std::ssize(quiet);
        std::vector<std::vector<int>> below;
        std::vector<int> waiting(n);
        std::vector<int> answer(n);
        for (int i = 0; i < n; ++i) {
            below.emplace_back();
            answer[i] = i;
        }
        for (const std::vector<int>& r : richer) {
            below[r[0]].push_back(r[1]);
            ++waiting[r[1]];
        }
        std::queue<int> ready;
        for (int i = 0; i < n; ++i)
            if (waiting[i] == 0) ready.push(i);
        while (!ready.empty()) {
            int x = ready.front();
            ready.pop();
            for (int y : below[x]) {
                if (quiet[answer[x]] < quiet[answer[y]]) answer[y] = answer[x];
                if (--waiting[y] == 0) ready.push(y);
            }
        }
        return answer;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
const POS = [[60, 250], [60, 180], [60, 90], [220, 180], [150, 40], [240, 40], [330, 40], [300, 250]];
function run(R, q) {
  const n = q.length, N = POS.slice(0, n).map(([x, y], i) => ({ id: i, label: `${i} (${q[i]})`, x, y })), a = q.map((_, i) => i), w = q.map((_, i) => R.filter(r => r[1] === i).length), Q = q.map((_, i) => i).filter(i => !w[i]), done = {}; const V = hl => [A.graph('person (loudness), arrows to poorer people', N, R, { directed: true, hl: { ...done, ...hl } }), A.arr('answer', a)]; A.step(`Start with the richest: ${Q.join(', ')}.`, V(Object.fromEntries(Q.map(i => [i, 'cur'])))); while (Q.length) { const x = Q.shift(), up = []; R.filter(r => r[0] === x).forEach(([, y]) => { if (q[a[x]] < q[a[y]]) { a[y] = a[x]; up.push(y); } if (!--w[y]) Q.push(y); }); done[x] = 'sel'; A.step(`${x} passes on ${a[x]}${up.length ? `: better for ${up.join(', ')}` : ', but nobody gains'}.`, V({ [x]: 'cur', ...Object.fromEntries(up.map(y => [y, 'ok'])) })); } A.step('Everyone is done.', A.arr('Result', a));
}
A.scenario('LeetCode example', '8 people', () => run([[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]], [3, 2, 5, 4, 6, 1, 7, 0]));
""",
        ),
        dict(
            name='Memoized DFS to richer people',
            idea='The quietest among all richer people is the quietest of the answers of those directly above.',
            approach=r"""
**Reuse the answers above.** Draw an edge from each person to those known to be richer. There are no cycles. The answer of `x` is the quietest of `x` itself and the answers of all direct richer people. Store each answer so it is computed only once.

* Time: **O(n + e)** — `e` relations, up to n²/2.
* Space: **O(n + e)** — neighbour lists, answers and recursion.
""",
            code=r"""
class LoudAndRich {
    std::vector<std::vector<int>> above;
    std::vector<int> quiet;
    std::vector<int> answer;

public:
    std::vector<int> loudAndRich(const std::vector<std::vector<int>>& richer, const std::vector<int>& quiet) {
        int n = std::ssize(quiet);
        this->quiet = quiet;
        above = {};
        for (int i = 0; i < n; ++i) above.emplace_back();
        for (const std::vector<int>& r : richer) above[r[1]].push_back(r[0]);
        answer.assign(n, -1);
        for (int i = 0; i < n; ++i) find(i);
        return answer;
    }

private:
    int find(int x) {
        if (answer[x] >= 0) return answer[x];
        answer[x] = x;
        for (int y : above[x])
            if (quiet[find(y)] < quiet[answer[x]]) answer[x] = answer[y];
        return answer[x];
    }
};
""",
            trace=r"""
const POS = [[60, 250], [60, 180], [60, 90], [220, 180], [150, 40], [240, 40], [330, 40], [300, 250]];
function run(R, q) {
  const n = q.length, N = POS.slice(0, n).map(([x, y], i) => ({ id: i, label: `${i} (${q[i]})`, x, y })), E = R.map(([a, b]) => [b, a]), ans = {}; const V = hl => [A.graph('person (loudness), arrows to richer people', N, E, { directed: true, hl: { ...Object.fromEntries(Object.keys(ans).map(k => [k, 'sel'])), ...hl } }), A.map('answer', ans)]; A.step('Follow the arrows to richer people.', V({})); const f = x => { if (ans[x] !== undefined) return ans[x]; const up = E.filter(e => e[0] === x).map(e => e[1]); let b = x; up.forEach(y => { const r = f(y); if (q[r] < q[b]) b = r; }); ans[x] = b; A.step(up.length ? `Person ${x}: compare own loudness ${q[x]} with the answers of ${up.join(', ')}. Quietest: ${b}.` : `Nobody is known to be richer than ${x}: the answer is ${x}.`, V({ [x]: 'cur', ...(b !== x ? { [b]: 'ok' } : {}) })); return b; }; for (let i = 0; i < n; i++) f(i); A.step('All answers are known.', A.arr('Result', q.map((_, i) => ans[i])));
}
A.scenario('LeetCode example', '8 people', () => run([[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]], [3, 2, 5, 4, 6, 1, 7, 0]));
A.scenario('A simple chain', '3 people', () => run([[2, 1], [1, 0]], [2, 0, 1]));
""",
        ),
    ],
)
