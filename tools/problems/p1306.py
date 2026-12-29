"""1306. Jump Game III"""

PROBLEM = dict(
    num=1306,
    slug='jump-game-iii',
    title='Jump Game III',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
From index `i`, you can jump to `i + arr[i]` or `i - arr[i]` inside the array. Return whether an index with the value 0 can be reached from `start`.

**Example**
```
[4,2,3,0,3,1,2], start = 5 → true
[4,2,3,0,3,1,2], start = 0 → true
[3,0,2,1,2], start = 2     → false
```

**Constraints**
* up to `5 * 10^4` numbers
""",
    test=r"""
static JumpGameThree solution;

TEST(examples) {
    expectTrue(solution.canReach({4, 2, 3, 0, 3, 1, 2}, 5));
    expectTrue(solution.canReach({4, 2, 3, 0, 3, 1, 2}, 0));
    expectFalse(solution.canReach({3, 0, 2, 1, 2}, 2));
    expectTrue(solution.canReach({0}, 0));
}
""",
    versions=[
        dict(
            name='Recursion with marks in the array',
            idea='Follow both jumps and make visited values negative.',
            approach=r"""
**Depth-first search.** The sign serves as the mark, so no second array is needed; the input is changed. A visited or outside index ends this way.

* Time: **O(n)** — each index at most once.
* Space: **O(n)** — recursion depth in the worst case.
""",
            code=r"""
class JumpGameThree {
public:
    bool canReach(std::vector<int>& arr, int start) {
        if (start < 0 || start >= std::ssize(arr) || arr[start] < 0) return false;
        if (arr[start] == 0) return true;
        int jump = arr[start];
        arr[start] = -jump;
        return canReach(arr, start + jump) || canReach(arr, start - jump);
    }
};
""",
            tc='n',
            sc='n',
            test=r"""
static JumpGameThree solution;

TEST(examples) {
    expectTrue(solution.canReach(lvalue(std::vector<int>{4, 2, 3, 0, 3, 1, 2}), 5));
    expectTrue(solution.canReach(lvalue(std::vector<int>{4, 2, 3, 0, 3, 1, 2}), 0));
    expectFalse(solution.canReach(lvalue(std::vector<int>{3, 0, 2, 1, 2}), 2));
    expectTrue(solution.canReach(lvalue(std::vector<int>{0}), 0));
}
""",
            trace=r"""
function run(a, s) {
  a = a.slice(); let d = 0; A.step(`Begin at index ${s}.`, A.arr('arr', a, { hl: { [s]: 'cur' } })); const f = i => { if (i < 0 || i >= a.length) { A.step(`Index ${i} is outside.`, A.arr('arr', a), A.vars({ depth: d })); return false; } if (a[i] < 0) { A.step(`Index ${i} was already visited.`, A.arr('arr', a, { hl: { [i]: 'bad' } }), A.vars({ depth: d })); return false; } if (!a[i]) { A.step(`Index ${i} holds 0.`, A.arr('arr', a, { hl: { [i]: 'ok' } }), A.vars({ depth: d })); return true; } const j = a[i]; a[i] = -j; A.step(`Mark index ${i}. Jump ${j} to the right or to the left.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.vars({ depth: d })); d++; const r = f(i + j) || f(i - j); d--; return r; }; const r = f(s); A.step(r ? 'A zero can be reached.' : 'No zero can be reached.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Reachable', 'start = 5', () => run([4, 2, 3, 0, 3, 1, 2], 5));
A.scenario('Going in circles', 'start = 2', () => run([3, 0, 2, 1, 2], 2));
""",
        ),
        dict(
            name='Breadth-first search',
            idea='Each index is a node with at most two edges; search for a zero.',
            approach=r"""
**Graph search.** Put the start into a queue. For each index taken out: a 0 ends the search; otherwise, add both targets if they are inside and new. Marks prevent endless loops.

* Time: **O(n)** — each index at most once.
* Space: **O(n)** — marks and queue.
""",
            code=r"""
class JumpGameThree {
public:
    bool canReach(const std::vector<int>& arr, int start) {
        std::vector<bool> seen(arr.size());
        std::queue<int> queue;
        queue.push(start);
        seen[start] = true;
        while (!queue.empty()) {
            int i = queue.front();
            queue.pop();
            if (arr[i] == 0) return true;
            for (int next : std::vector<int>{i - arr[i], i + arr[i]}) {
                if (next < 0 || next >= std::ssize(arr) || seen[next]) continue;
                seen[next] = true;
                queue.push(next);
            }
        }
        return false;
    }
};
""",
            trace=r"""
function run(a, s) {
  const S = { [s]: 'sel' }, q = [s]; A.step(`Begin at index ${s}.`, A.arr('arr', a, { hl: { [s]: 'cur' } }), A.arr('queue', q, { noIdx: true })); while (q.length) { const i = q.shift(); if (!a[i]) { A.step(`Index ${i} holds 0: reached.`, A.arr('arr', a, { hl: { ...S, [i]: 'ok' } })); A.step('A zero can be reached.', A.text('Result', true, 'ok')); return; } const N = [i - a[i], i + a[i]].filter(x => x >= 0 && x < a.length), M = N.filter(x => !S[x]); M.forEach(x => { S[x] = 'sel'; }); q.push(...new Set(M)); A.step(`From ${i}, ${a[i]} step${a[i] > 1 ? 's' : ''}: ${N.length ? N.join(' or ') : 'no target inside'}${N.length && !M.length ? ', already known' : ''}.`, A.arr('arr', a, { hl: { ...S, ...Object.fromEntries(M.map(x => [x, 'alt'])), [i]: 'cur' } }), A.arr('queue', q, { noIdx: true })); } A.step('The queue is empty.', A.arr('arr', a, { hl: S })); A.step('No zero can be reached.', A.text('Result', false, 'bad'));
}
A.scenario('Reachable', 'start = 5', () => run([4, 2, 3, 0, 3, 1, 2], 5));
A.scenario('Going in circles', 'start = 2', () => run([3, 0, 2, 1, 2], 2));
""",
        ),
    ],
)
