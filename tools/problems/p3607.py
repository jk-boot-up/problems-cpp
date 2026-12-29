"""3607. Power Grid Maintenance"""

PROBLEM = dict(
    num=3607,
    slug='power-grid-maintenance',
    title='Power Grid Maintenance',
    diff='Medium',
    topic='Union Find',
    spec=r"""
Stations `1` to `c` are joined by cables into grids and all start online. Query `[2, x]` takes station `x` offline (cables stay). Query `[1, x]` asks who handles a check of `x`: `x` itself if online, otherwise the online station with the smallest number in its grid, or -1. Return the answers of all queries of type 1.

**Example**
```
c = 5, connections = [[1,2],[2,3],[3,4],[4,5]], queries = [[1,3],[2,1],[1,1],[2,2],[1,2]] → [3,2,3]
c = 3, connections = [], queries = [[1,1],[2,1],[1,1]]                                     → [1,-1]
```

**Constraints**
* `c, n <= 10^5`, up to `2 * 10^5` queries
""",
    test=r"""
static PowerGridMaintenance solution;

TEST(examples) {
    expectEqual({3, 2, 3},
                solution.processQueries(5, {{1, 2}, {2, 3}, {3, 4}, {4, 5}}, {{1, 3}, {2, 1}, {1, 1}, {2, 2}, {1, 2}}));
    expectEqual({1, -1}, solution.processQueries(3, {}, {{1, 1}, {2, 1}, {1, 1}}));
    expectEqual({4, 4, -1}, solution.processQueries(4, {{1, 3}, {4, 2}}, {{2, 2}, {1, 2}, {1, 4}, {2, 4}, {1, 2}}));
}
""",
    versions=[
        dict(
            name='Search the grid for each check',
            idea='Run a breadth-first search over the cables whenever the station is offline.',
            approach=r"""
**Search on demand.** From the offline station, visit its whole grid (cables of offline stations still connect) and take the smallest online number.

* Time: **O(q · (c + n))** — a search per check.
* Space: **O(c + n)** — neighbour lists, queue and marks.
""",
            code=r"""
class PowerGridMaintenance {
public:
    std::vector<int> processQueries(int c, const std::vector<std::vector<int>>& connections,
                                    const std::vector<std::vector<int>>& queries) {
        std::vector<std::vector<int>> near(c + 1);
        for (const std::vector<int>& e : connections) {
            near[e[0]].push_back(e[1]);
            near[e[1]].push_back(e[0]);
        }
        std::vector<bool> offline(c + 1);
        std::vector<int> answers;
        for (const std::vector<int>& q : queries) {
            if (q[0] == 2) offline[q[1]] = true;
            else answers.push_back(offline[q[1]] ? smallest(near, offline, q[1]) : q[1]);
        }
        return answers;
    }

private:
    int smallest(const std::vector<std::vector<int>>& near, const std::vector<bool>& offline, int start) {
        std::vector<bool> seen(offline.size());
        std::queue<int> queue;
        queue.push(start);
        seen[start] = true;
        int best = -1;
        while (!queue.empty()) {
            int x = queue.front();
            queue.pop();
            if (!offline[x] && (best < 0 || x < best)) best = x;
            for (int y : near[x]) {
                if (seen[y]) continue;
                seen[y] = true;
                queue.push(y);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(c, E, Q) {
  const N = [...Array(c).keys()].map(i => ({ id: i + 1, label: i + 1, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / c)), y: Math.round(145 - 105 * Math.cos(2 * Math.PI * i / c)) })), off = {}, o = []; const V = hl => A.graph('stations', N, E, { hl: { ...Object.fromEntries(Object.keys(off).map(k => [k, 'bad'])), ...hl } }); A.step('Search the grid only when a station is offline.', V({})); for (const [t, x] of Q) { if (t === 2) { off[x] = 1; A.step(`Station ${x} goes offline.`, V({})); continue; } if (!off[x]) { o.push(x); A.step(`Check ${x}: online.`, V({ [x]: 'ok' }), A.arr('answers', o)); continue; } const s = [x]; for (const y of s) E.forEach(([a, b]) => { const z = a === y ? b : b === y ? a : 0; if (z && !s.includes(z)) s.push(z); }); A.step(`Check ${x}: offline. Visit its grid: ${s.join(', ')}.`, V(Object.fromEntries(s.map(y => [y, off[y] ? 'bad' : 'cur'])))); const g = s.filter(y => !off[y]), r = g.length ? Math.min(...g) : -1; o.push(r); A.step(r > 0 ? `The smallest online station is ${r}.` : 'Nobody is online.', V(r > 0 ? { [r]: 'ok' } : {}), A.arr('answers', o)); } A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Two grids', '6 stations', () => run(6, [[1, 4], [4, 6], [2, 5]], [[2, 4], [1, 4], [2, 5], [1, 5], [2, 2], [1, 5]]));
""",
        ),
        dict(
            name='Grid lists with moving pointers',
            idea='Stations only go offline, so a pointer into the sorted list of each grid never has to go back.',
            approach=r"""
**Union find plus sorted members.** Find the grids with union find. Adding the stations in increasing order gives a sorted list per grid. For a check of an offline station, move the pointer of the grid past all offline stations; the next one is the answer. As no station ever returns, each is passed only once.

* Time: **O((c + n) log c + q)** — unions with path halving; all pointer moves together are O(c).
* Space: **O(c)** — parents, lists and pointers.
""",
            code=r"""
class PowerGridMaintenance {
public:
    std::vector<int> processQueries(int c, const std::vector<std::vector<int>>& connections,
                                    const std::vector<std::vector<int>>& queries) {
        std::vector<int> parent(c + 1);
        std::vector<int> next(c + 1);
        std::vector<std::vector<int>> members;
        for (int i = 0; i <= c; ++i) {
            parent[i] = i;
            members.emplace_back();
        }
        for (const std::vector<int>& e : connections) parent[find(parent, e[0])] = find(parent, e[1]);
        for (int i = 1; i <= c; ++i) members[find(parent, i)].push_back(i);
        std::vector<bool> offline(c + 1);
        std::vector<int> answers;
        for (const std::vector<int>& q : queries) {
            int x = q[1];
            if (q[0] == 2) offline[x] = true;
            else if (!offline[x]) answers.push_back(x);
            else {
                int grid = find(parent, x);
                const std::vector<int>& list = members[grid];
                while (next[grid] < std::ssize(list) && offline[list[next[grid]]]) ++next[grid];
                answers.push_back(next[grid] < std::ssize(list) ? list[next[grid]] : -1);
            }
        }
        return answers;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(c, E, Q) {
  const N = [...Array(c).keys()].map(i => ({ id: i + 1, label: i + 1, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / c)), y: Math.round(145 - 105 * Math.cos(2 * Math.PI * i / c)) })), p = [...Array(c + 1).keys()], f = x => (p[x] === x ? x : f(p[x])), off = {}, o = []; E.forEach(([a, b]) => (p[f(a)] = f(b))); const G = x => [...Array(c).keys()].map(i => i + 1).filter(y => f(y) === f(x)); const V = hl => A.graph('stations', N, E, { hl: { ...Object.fromEntries(Object.keys(off).map(k => [k, 'bad'])), ...hl } }); A.step('Find the grids. All stations are online.', V({})); for (const [t, x] of Q) { if (t === 2) { off[x] = 1; A.step(`Station ${x} goes offline.`, V({})); continue; } if (!off[x]) { o.push(x); A.step(`Check ${x}: it is online and handles it itself.`, V({ [x]: 'ok' }), A.arr('answers', o)); continue; } const g = G(x), r = g.find(y => !off[y]) ?? -1; o.push(r); A.step(`Check ${x}: offline. ${r > 0 ? `The first online station of its grid is ${r}` : 'Its whole grid is offline'}.`, V(r > 0 ? { [r]: 'ok' } : {}), A.arr('sorted grid', g, { noIdx: true, hl: Object.fromEntries(g.map((y, i) => [i, off[y] ? 'bad' : y === r ? 'ok' : ''])) }), A.arr('answers', o)); } A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('One long grid', '5 stations', () => run(5, [[1, 2], [2, 3], [3, 4], [4, 5]], [[1, 3], [2, 1], [1, 1], [2, 2], [1, 2]]));
A.scenario('Two grids', '6 stations', () => run(6, [[1, 4], [4, 6], [2, 5]], [[2, 4], [1, 4], [2, 5], [1, 5], [2, 2], [1, 5]]));
""",
        ),
    ],
)
