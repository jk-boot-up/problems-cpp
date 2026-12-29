"""406. Queue Reconstruction by Height"""

PROBLEM = dict(
    num=406,
    slug='queue-reconstruction-by-height',
    title='Queue Reconstruction by Height',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Each person is `[h, k]`: height `h`, and exactly `k` people **in front** of them have height `>= h`. Reconstruct the queue from a shuffled
list.

**Example**
```
[[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]] → [[5,0],[7,0],[5,2],[6,1],[4,4],[7,1]]
```

**Constraints**
* `1 <= n <= 2000`; a valid queue always exists
""",
    test=r"""
static QueueReconstruction solution;

TEST(examples) {
    expectEqual({{5, 0}, {7, 0}, {5, 2}, {6, 1}, {4, 4}, {7, 1}},
                solution.reconstructQueue({{7, 0}, {4, 4}, {7, 1}, {5, 0}, {6, 1}, {5, 2}}));
    expectEqual({{4, 0}, {5, 0}, {2, 2}, {3, 2}, {1, 4}, {6, 0}},
                solution.reconstructQueue({{6, 0}, {5, 0}, {4, 0}, {3, 2}, {2, 2}, {1, 4}}));
}
""",
    versions=[
        dict(
            name='Sort tall-first, insert at k',
            idea='Place the tallest people first; a shorter person inserted later at index k does not disturb anyone taller.',
            approach=r"""
**Tall first.** Sort by height descending, and by `k` ascending for equal heights. Insert each person at index `k` of the result. Everyone
already placed is at least as tall, so exactly `k` of them end up in front; people inserted later are shorter and invisible to them.

* Time: **O(n²)** — list insertions.
* Space: **O(n)** — the result list.
""",
            code=r"""
class QueueReconstruction {
public:
    std::vector<std::vector<int>> reconstructQueue(const std::vector<std::vector<int>>& people) {
        std::vector<std::vector<int>> p = people;
        std::stable_sort(p.begin(), p.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? b[0] < a[0] : a[1] < b[1];
        });
        std::vector<std::vector<int>> queue;
        for (const std::vector<int>& person : p) queue.insert(queue.begin() + person[1], person);
        return queue;
    }
};
""",
            trace=r"""
function run(people) {
  const p = people.slice().sort((a, b) => b[0] - a[0] || a[1] - b[1]), q = [];
  A.step('Sort tallest first (ties by k). Each person is inserted at index k.', A.arr('input', people.map(x => `[${x}]`)), A.arr('sorted', p.map(x => `[${x}]`)));
  p.forEach(x => {
    q.splice(x[1], 0, x);
    A.step(`Insert [${x}] at index ${x[1]}: everyone already placed is at least ${x[0]} tall, so exactly ${x[1]} of them are in front.`, A.arr('queue', q.map(y => `[${y}]`), { hl: { [x[1]]: 'ok' } }));
  });
  A.step('Every k is satisfied.', A.arr('queue', q.map(y => `[${y}]`)));
}
A.scenario('Example', '[[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]]', () => run([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]));
""",
        ),
        dict(
            name='Fill the free places',
            idea='Place the shortest person first and count free places.',
            approach=r"""
**The other way around.** All who come later are at least as tall, so they will count for the person who is placed now. A person with `k` therefore needs exactly `k` free places in front. For equal heights, the larger `k` comes first. Nobody is moved afterwards.

* Time: **O(n²)** — a search for the place per person.
* Space: **O(n)** — the result.
""",
            code=r"""
class QueueReconstruction {
public:
    std::vector<std::vector<int>> reconstructQueue(std::vector<std::vector<int>> people) {
        std::sort(people.begin(), people.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] > b[1];
        });
        std::vector<std::vector<int>> queue(people.size());  // an empty vector is a free place
        for (const std::vector<int>& person : people) {
            int place = 0;
            for (int free = person[1]; free > 0 || !queue[place].empty(); ++place)
                if (queue[place].empty()) --free;
            queue[place] = person;
        }
        return queue;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P) {
  const S = P.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]), Q = Array(P.length).fill(''), T = S.map(p => p.join(':')); A.step('Height and number of taller people in front, sorted by height.', A.arr('people', T, { noIdx: true })); S.forEach((p, i) => { let j = 0, f = p[1]; const C = {}; while (f > 0 || Q[j]) { if (!Q[j]) { f--; C[j] = 'sel'; } j++; } Q[j] = T[i]; A.step(`${T[i]}: leave ${p[1]} free place${p[1] === 1 ? '' : 's'} in front, take place ${j}.`, A.arr('people', T, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('queue', Q, { hl: { ...C, [j]: 'ok' } })); }); A.step('Done.', A.arr('Result', Q));
}
A.scenario('Six people', 'heights 4 to 7', () => run([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]));
""",
        ),
    ],
)
