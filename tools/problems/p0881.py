"""881. Boats to Save People"""

PROBLEM = dict(
    num=881,
    slug='boats-to-save-people',
    title='Boats to Save People',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Each boat carries at most two people with total weight at most `limit` (every person weighs at most `limit`). Return the minimum number of
boats.

**Example**
```
people = [1,2], limit = 3 → 1,   [3,2,2,1], limit = 3 → 3,   [3,5,3,4], limit = 5 → 4
```

**Constraints**
* `1 <= people.length <= 5 * 10^4`
""",
    test=r"""
static BoatsToSavePeople solution;

TEST(examples) {
    expectEqual(1, solution.numRescueBoats({1, 2}, 3));
    expectEqual(3, solution.numRescueBoats({3, 2, 2, 1}, 3));
    expectEqual(4, solution.numRescueBoats({3, 5, 3, 4}, 5));
}
""",
    versions=[
        dict(
            name='Sort + two pointers',
            idea='Sort; the heaviest person shares a boat with the lightest if they fit, otherwise goes alone.',
            approach=r"""
**Greedy pairing.** Sort. The heaviest person needs a boat anyway; if the lightest fits too, they share. Move the pointers inward.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's stack.
""",
            code=r"""
class BoatsToSavePeople {
public:
    int numRescueBoats(const std::vector<int>& people, int limit) {
        std::vector<int> p = people;
        std::sort(p.begin(), p.end());
        int boats = 0;
        for (int l = 0, r = std::ssize(p) - 1; l <= r; --r) {
            if (p[l] + p[r] <= limit) ++l;
            ++boats;
        }
        return boats;
    }
};
""",
            trace=r"""
function run(people, limit) {
  const p = people.slice().sort((a, b) => a - b); let boats = 0; const hl = {};
  A.step(`Sort the weights. The heaviest person always needs a boat; the lightest joins if the pair weighs at most ${limit}.`, A.arr('weights', p));
  for (let l = 0, r = p.length - 1; l <= r; r--) {
    const pair = l < r && p[l] + p[r] <= limit; boats++;
    hl[r] = 'ok'; if (pair) hl[l] = 'ok';
    A.step(pair ? `${p[r]} and ${p[l]} share boat ${boats} (${p[l] + p[r]} ≤ ${limit}).` : `${p[r]} goes alone in boat ${boats}.`, A.arr('weights', p, { hl: { ...hl, [r]: 'cur', ...(pair ? { [l]: 'cur' } : {}) } }), A.vars({ boats }));
    if (p[l] + p[r] <= limit) l++;
  }
  A.step(`${boats} boats.`, A.text('Result', boats, 'ok'));
}
A.scenario('limit = 3', 'people = [3,2,2,1]', () => run([3, 2, 2, 1], 3));
""",
        ),
        dict(
            name='Count the weights',
            idea='Counting sort replaces the comparison sort before the same pairing.',
            approach=r"""
**Weights as indices.** No person is heavier than `limit`, so one counter per weight is enough. The two pointers move over weights instead of persons: the heaviest one takes the lightest one along if both fit.

* Time: **O(n + limit)** — counting, and each pointer moves over all weights once.
* Space: **O(limit)** — the counters.
""",
            code=r"""
class BoatsToSavePeople {
public:
    int numRescueBoats(const std::vector<int>& people, int limit) {
        std::vector<int> count(limit + 1);
        for (int weight : people) ++count[weight];
        int boats = 0, left = std::ssize(people), light = 1, heavy = limit;
        while (left > 0) {
            while (count[heavy] == 0) --heavy;
            --count[heavy];
            --left;
            ++boats;
            while (left > 0 && count[light] == 0) ++light;
            if (left > 0 && light + heavy <= limit) {
                --count[light];
                --left;
            }
        }
        return boats;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P, L) {
  const C = new Array(L + 1).fill(0); A.step('Count each weight.', A.arr('people', P)); P.forEach((w, i) => { C[w]++; A.step(`Weight ${w}: ${C[w]}.`, A.arr('people', P, { hl: { [i]: 'cur' } }), A.arr('count', C, { hl: { [w]: 'ok' } })); }); let n = P.length, b = 0, l = 1, h = L; while (n) { while (!C[h]) h--; C[h]--; n--; b++; while (n && !C[l]) l++; const two = n && l + h <= L; if (two) { C[l]--; n--; } A.step(two ? `Boat ${b}: ${h} and ${l} together weigh ${h + l}.` : `Boat ${b}: ${h} goes alone${n ? `, ${h} + ${l} is too much` : ''}.`, A.arr('count', C, { hl: { ...(two ? { [l]: 'ok' } : {}), [h]: 'cur' } }), A.vars({ boats: b, 'people left': n })); } A.step(`${b} boats.`, A.text('Result', b, 'ok'));
}
A.scenario('Limit 3', '[3,2,2,1]', () => run([3, 2, 2, 1], 3));
A.scenario('Limit 5', '[3,5,3,4]', () => run([3, 5, 3, 4], 5));
""",
        ),
    ],
)
