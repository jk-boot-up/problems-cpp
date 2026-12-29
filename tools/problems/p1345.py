"""1345. Jump Game IV"""

PROBLEM = dict(
    num=1345,
    slug='jump-game-iv',
    title='Jump Game IV',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
From index `i` you may go to `i + 1`, `i - 1`, or any `j` with `arr[j] == arr[i]`. Return the smallest number of steps from the first to the last index.

**Example**
```
[100,-23,-23,404,100,23,23,23,3,404] → 3
[7]                                  → 0
[7,6,9,6,9,6,9,7]                    → 1
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`
""",
    test=r"""
static JumpToEqualValues solution;

TEST(examples) {
    expectEqual(3, solution.minJumps({100, -23, -23, 404, 100, 23, 23, 23, 3, 404}));
    expectEqual(0, solution.minJumps({7}));
    expectEqual(1, solution.minJumps({7, 6, 9, 6, 9, 6, 9, 7}));
    expectEqual(2, solution.minJumps({6, 1, 9}));
    expectEqual(3, solution.minJumps({11, 22, 7, 7, 7, 7, 7, 7, 7, 22, 13}));
}
""",
    versions=[
        dict(
            name='Scan for equal values each time',
            idea='Look through the whole array for every index taken from the queue.',
            approach=r"""
**Without preparation.** The same search, but the equal values are looked for again and again. With many equal numbers this becomes slow.

* Time: **O(n²)** — a scan per index.
* Space: **O(n)** — steps and queue.
""",
            code=r"""
class JumpToEqualValues {
public:
    int minJumps(const std::vector<int>& arr) {
        int n = std::ssize(arr);
        std::vector<int> steps(n, -1);
        steps[0] = 0;
        std::queue<int> queue;
        queue.push(0);
        while (steps[n - 1] < 0) {
            int i = queue.front();
            queue.pop();
            for (int j = 0; j < n; ++j) {
                if (steps[j] >= 0 || (arr[j] != arr[i] && std::abs(i - j) != 1)) continue;
                steps[j] = steps[i] + 1;
                queue.push(j);
            }
        }
        return steps[n - 1];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, D = a.map(() => ''); D[0] = 0; const Q = [0]; A.step('Start at index 0.', A.arr('arr', a), A.arr('steps', D)); while (D[n - 1] === '') { const i = Q.shift(), N = []; a.forEach((x, j) => { if (D[j] === '' && (x === a[i] || Math.abs(i - j) === 1)) { D[j] = D[i] + 1; Q.push(j); N.push(j); } }); A.step(`From index ${i} (value ${a[i]}): ${N.length ? `reach ${N.join(', ')}` : 'nothing new'}.`, A.arr('arr', a, { hl: { ...Object.fromEntries(N.map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('steps', D), A.arr('queue', Q, { noIdx: true })); } A.step(`${D[n - 1]} steps.`, A.text('Result', D[n - 1], 'ok'));
}
A.scenario('Large group on the way', '[1,2,7,7,7,2,3]', () => run([1, 2, 7, 7, 7, 2, 3]));
""",
        ),
        dict(
            name='BFS that uses each value once',
            idea='When one index of a value is reached, all others are one step away; afterwards the group can be deleted.',
            approach=r"""
**Clear used groups.** Equal values form a complete graph with up to n² edges. But a breadth-first search needs them only once: the first index of the group adds all the others, and then the group is removed from the map.

* Time: **O(n)** — each index is queued once, each group used once.
* Space: **O(n)** — groups, marks and queue.
""",
            code=r"""
class JumpToEqualValues {
public:
    int minJumps(const std::vector<int>& arr) {
        int n = std::ssize(arr);
        MyHashMap<int, std::vector<int>> places;
        for (int i = 0; i < n; ++i) places[arr[i]].push_back(i);
        std::vector<bool> seen(n);
        seen[0] = true;
        std::queue<int> queue;
        queue.push(0);
        for (int steps = 0;; ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                int i = queue.front();
                queue.pop();
                if (i == n - 1) return steps;
                std::vector<int> next = places.getOrDefault(arr[i], {});
                places.erase(arr[i]);
                next.push_back(i + 1);
                if (i > 0) next.push_back(i - 1);
                for (int j : next) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    queue.push(j);
                }
            }
        }
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, D = a.map(() => ''), G = new Set(a); D[0] = 0; let L = [0]; A.step('Start at index 0.', A.arr('arr', a, { hl: { 0: 'cur' } }), A.arr('steps', D)); for (let s = 1; L.length; s++) { const N = [], u = []; for (const i of L) { const x = [i + 1, i - 1]; if (G.has(a[i])) { G.delete(a[i]); const e = a.map((v, j) => j).filter(j => a[j] === a[i]); if (e.length > 1) u.push(a[i]); x.push(...e); } for (const j of x) if (j >= 0 && j < n && D[j] === '') { D[j] = s; N.push(j); } } A.step(`Step ${s}: reach ${N.length ? `ind${N.length > 1 ? 'ices' : 'ex'} ${N.join(', ')}` : 'nothing new'}.${u.length ? ` The group${u.length > 1 ? 's' : ''} of ${u.join(', ')} ${u.length > 1 ? 'are' : 'is'} used up.` : ''}`, A.arr('arr', a, { hl: { ...Object.fromEntries(L.map(i => [i, 'sel'])), ...Object.fromEntries(N.map(i => [i, i === n - 1 ? 'ok' : 'cur'])) } }), A.arr('steps', D)); if (N.includes(n - 1)) { A.step(`${s} steps.`, A.text('Result', s, 'ok')); return; } L = N; }
}
A.scenario('Jump back once', '10 numbers', () => run([100, -23, -23, 404, 100, 23, 23, 23, 3, 404]));
A.scenario('Large group on the way', '[1,2,7,7,7,2,3]', () => run([1, 2, 7, 7, 7, 2, 3]));
""",
        ),
    ],
)
