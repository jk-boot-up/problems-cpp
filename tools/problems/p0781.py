"""781. Rabbits in Forest"""

PROBLEM = dict(
    num=781,
    slug='rabbits-in-forest',
    title='Rabbits in Forest',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
Each asked rabbit tells how many other rabbits have its colour. Given the `answers`, return the smallest possible number of rabbits in the forest.

**Example**
```
[1,1,2]    → 5
[10,10,10] → 11
```

**Constraints**
* `1 <= answers.length <= 1000`, `0 <= answers[i] < 1000`
""",
    test=r"""
static RabbitsInForest solution;

TEST(examples) {
    expectEqual(5, solution.numRabbits({1, 1, 2}));
    expectEqual(11, solution.numRabbits({10, 10, 10}));
    expectEqual(5, solution.numRabbits({1, 0, 1, 0, 0}));
    expectEqual(11, solution.numRabbits({2, 2, 2, 2, 2, 2, 2, 1, 1}));
}
""",
    versions=[
        dict(
            name='Sort and cut into groups',
            idea='After sorting, equal answers are together and every x + 1 of them share a colour.',
            approach=r"""
**Jump over groups.** At the start of a group with answer `x`, add `x + 1` and skip up to `x` following equal answers.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class RabbitsInForest {
public:
    int numRabbits(std::vector<int> answers) {
        std::sort(answers.begin(), answers.end());
        int rabbits = 0;
        for (int i = 0; i < std::ssize(answers);) {
            int x = answers[i], end = i + x + 1;
            rabbits += x + 1;
            while (i < std::ssize(answers) && i < end && answers[i] == x) ++i;
        }
        return rabbits;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let n = 0; A.step('Sort the answers.', A.arr('answers', a)); for (let i = 0; i < a.length;) { const x = a[i], s = i; n += x + 1; while (i < a.length && i <= s + x && a[i] === x) i++; A.step(`Positions ${s}${i - 1 > s ? ` to ${i - 1}` : ''} form one group of ${x + 1}${i - s < x + 1 ? `; ${x + 1 - i + s} of them ${x + 1 - i + s > 1 ? 'were' : 'was'} not asked` : ''}.`, A.arr('answers', a, { range: [s, i - 1] }), A.vars({ rabbits: n })); } A.step(`At least ${n} rabbits.`, A.text('Result', n, 'ok'));
}
A.scenario('A group overflows', '[2,1,1,2,1]', () => run([2, 1, 1, 2, 1]));
""",
        ),
        dict(
            name='Groups of equal answers',
            idea='Rabbits that answer x come in colour groups of x + 1; count how many groups are needed.',
            approach=r"""
**Fill a group before opening the next.** A rabbit answering `x` belongs to a colour with `x + 1` rabbits. Up to `x + 1` of them can give this answer. Keep the open places per answer: if one is free, use it; otherwise open a new group, adding `x + 1` rabbits and leaving `x` places.

* Time: **O(n)** — one pass.
* Space: **O(n)** — a counter per answer.
""",
            code=r"""
class RabbitsInForest {
public:
    int numRabbits(const std::vector<int>& answers) {
        MyHashMap<int, int> places;
        int rabbits = 0;
        for (int x : answers) {
            int free = places.getOrDefault(x, 0);
            if (free == 0) {
                rabbits += x + 1;
                places[x] = x;
            } else places[x] = free - 1;
        }
        return rabbits;
    }
};
""",
            trace=r"""
function run(a) {
  const p = {}; let n = 0; A.step('A rabbit that answers x belongs to a group of x + 1.', A.arr('answers', a)); a.forEach((x, i) => { const o = !p[x]; if (o) { n += x + 1; p[x] = x; } else p[x]--; A.step(o ? `Answer ${x}: open a new group of ${x + 1}; ${x} place${x === 1 ? ' is' : 's are'} still free.` : `Answer ${x}: this rabbit fits into the open group.`, A.arr('answers', a, { hl: { [i]: o ? 'cur' : 'ok' } }), A.map('free places by answer', p), A.vars({ rabbits: n })); }); A.step(`At least ${n} rabbits.`, A.text('Result', n, 'ok'));
}
A.scenario('Two groups', '[1,1,2]', () => run([1, 1, 2]));
A.scenario('A group overflows', '[1,1,1,2,2]', () => run([1, 1, 1, 2, 2]));
""",
        ),
    ],
)
