"""621. Task Scheduler"""

PROBLEM = dict(
    num=621,
    slug='task-scheduler',
    title='Task Scheduler',
    diff='Medium',
    topic='Heap',
    spec=r"""
CPU tasks are letters; each takes one interval. The same task must be separated by at least `n` intervals (idle intervals allowed).
Return the minimum number of intervals to finish all tasks.

**Example**
```
tasks = [A,A,A,B,B,B], n = 2 → 8   (A B idle A B idle A B)
tasks = [A,C,A,B,D,B], n = 1 → 6
```

**Constraints**
* `1 <= tasks.length <= 10^4`; `0 <= n <= 100`
""",
    test=r"""
static TaskScheduler solution;

TEST(examples) {
    expectEqual(8, solution.leastInterval("AAABBB", 2));
    expectEqual(6, solution.leastInterval("ACABDB", 1));
    expectEqual(10, solution.leastInterval("AAABBB", 3));
    expectEqual(6, solution.leastInterval("AAABBB", 0));
}
""",
    versions=[
        dict(
            name='Greedy simulation with a max-heap',
            idea='Each round of n + 1 slots, run the most frequent remaining tasks first.',
            approach=r"""
**Simulation.** Keep counts in a max-heap. Each round, pop up to `n + 1` tasks, run them, and push back the ones with work left. A round
that is not the last counts `n + 1` intervals.

* Time: **O(N log 26)** — one heap operation per executed task.
* Space: **O(1)** — at most 26 heap entries.
""",
            code=r"""
class TaskScheduler {
public:
    int leastInterval(const std::string& tasks, int n) {
        std::vector<int> count(26);
        for (char t : tasks) ++count[t - 'A'];
        std::priority_queue<int> heap;
        for (int c : count) {
            if (c > 0) heap.push(c);
        }
        int time = 0;
        while (!heap.empty()) {
            std::vector<int> left;
            int ran = 0;
            for (int i = 0; i <= n && !heap.empty(); ++i, ++ran) {
                int c = heap.top() - 1;
                heap.pop();
                if (c > 0) left.push_back(c);
            }
            for (int c : left) heap.push(c);
            time += heap.empty() ? ran : n + 1;
        }
        return time;
    }
};
""",
            trace=r"""
function run(tasks, n) {
  const cnt = {}; [...tasks].forEach(t => (cnt[t] = (cnt[t] || 0) + 1));
  let time = 0, round = 0;
  while (Object.values(cnt).some(c => c > 0)) {
    const pick = Object.keys(cnt).filter(t => cnt[t] > 0).sort((a, b) => cnt[b] - cnt[a]).slice(0, n + 1);
    pick.forEach(t => cnt[t]--);
    const last = !Object.values(cnt).some(c => c > 0);
    time += last ? pick.length : n + 1; round++;
    A.step(`Round ${round}: run ${pick.join(' ')}${!last && pick.length < n + 1 ? ` and idle ${n + 1 - pick.length}` : ''}. Time: ${time}.`, A.map('remaining', cnt), A.vars({ time }));
  }
  A.step(`Total: ${time} intervals.`, A.text('Result', time, 'ok'));
}
A.scenario('n = 2', 'tasks = AAABBB', () => run('AAABBB', 2));
""",
        ),
        dict(
            name='Counting formula',
            idea='The most frequent task fixes a frame of (maxCount − 1) blocks of n + 1 slots; the others fill the gaps.',
            approach=r"""
**Frame counting.** Let `maxCount` be the highest frequency and `tied` the number of tasks with that frequency. The busiest task needs
`(maxCount - 1)` full blocks of `n + 1` slots plus a final block of `tied` slots. If there are more tasks than that, no idle time is needed:
the answer is `max(tasks.length, (maxCount - 1) * (n + 1) + tied)`.

* Time: **O(N)** — one counting pass.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class TaskScheduler {
public:
    int leastInterval(const std::string& tasks, int n) {
        std::vector<int> count(26);
        for (char t : tasks) ++count[t - 'A'];
        int maxCount = 0, tied = 0;
        for (int c : count) {
            if (c > maxCount) {
                maxCount = c;
                tied = 1;
            } else if (c == maxCount) ++tied;
        }
        return std::max(static_cast<int>(tasks.size()), (maxCount - 1) * (n + 1) + tied);
    }
};
""",
            trace=r"""
function run(tasks, n) {
  const cnt = {}; [...tasks].forEach(t => (cnt[t] = (cnt[t] || 0) + 1));
  const maxc = Math.max(...Object.values(cnt)), tied = Object.values(cnt).filter(c => c === maxc).length;
  A.step(`The most frequent task appears ${maxc} times (${tied} task${tied > 1 ? 's' : ''} tie). It needs ${maxc - 1} gaps of ${n} slots between its runs.`, A.map('counts', cnt));
  const blocks = [];
  const top = Object.keys(cnt).filter(t => cnt[t] === maxc), rest = [...tasks].filter(t => !top.includes(t));
  for (let b = 0; b < maxc; b++) { const row = top.slice(); if (b < maxc - 1) while (row.length < n + 1) row.push(rest.length ? rest.shift() : 'idle'); blocks.push(row); }
  A.step(`Lay out ${maxc - 1} full blocks of ${n + 1} slots plus a last block with the ${tied} busiest task${tied > 1 ? 's' : ''}. Other tasks fill the gaps; leftover gaps are idle.`, A.grid('schedule', blocks.map(r => r.concat(new Array(n + 1 - r.length).fill('')))));
  const frame = (maxc - 1) * (n + 1) + tied, ans = Math.max(tasks.length, frame);
  A.step(`Frame size: (${maxc} − 1) × ${n + 1} + ${tied} = ${frame}. ${tasks.length > frame ? 'There are more tasks than slots, so no idling is needed.' : ''} Answer: ${ans}.`, A.text('Result', ans, 'ok'));
}
A.scenario('n = 2', 'tasks = AAABBB', () => run('AAABBB', 2));
A.scenario('Many kinds', 'tasks = AAABCDEFG, n = 2', () => run('AAABCDEFG', 2));
""",
        ),
    ],
)
