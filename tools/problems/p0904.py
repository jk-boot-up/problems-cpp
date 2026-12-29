"""904. Fruit Into Baskets"""

PROBLEM = dict(
    num=904,
    slug='fruit-into-baskets',
    title='Fruit Into Baskets',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
`fruits[i]` is the type of tree `i`. Starting at any tree, you move right and must pick one fruit from every tree, but you have only two baskets, each for a single type. Return the most
fruits you can pick.

**Example**
```
[1,2,1]      → 3
[0,1,2,2]    → 3
[1,2,3,2,2]  → 4
```

**Constraints**
* `1 <= fruits.length <= 10^5`
""",
    test=r"""
static FruitIntoBaskets solution;

TEST(examples) {
    expectEqual(3, solution.totalFruit({1, 2, 1}));
    expectEqual(3, solution.totalFruit({0, 1, 2, 2}));
    expectEqual(4, solution.totalFruit({1, 2, 3, 2, 2}));
    expectEqual(5, solution.totalFruit({3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4}));
}
""",
    versions=[
        dict(
            name='Start at every tree',
            idea='From each tree, walk right until a third type appears.',
            approach=r"""
**Brute force.** Remember the two basket types while walking and stop at the first fruit that fits neither.

* Time: **O(n²)** — one walk per start.
* Space: **O(1)**
""",
            code=r"""
class FruitIntoBaskets {
public:
    int totalFruit(const std::vector<int>& fruits) {
        int best = 0;
        for (int i = 0; i < std::ssize(fruits); ++i) {
            int a = fruits[i], b = -1, j = i;
            for (; j < std::ssize(fruits); ++j) {
                if (fruits[j] == a || fruits[j] == b) continue;
                if (b != -1) break;
                b = fruits[j];
            }
            best = std::max(best, j - i);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let best = 0; A.step('Start at each tree and walk until a third type appears.', A.arr('trees', a));
  a.forEach((_, i) => { const s = new Set(); let j = i; while (j < a.length && (s.has(a[j]) || s.size < 2)) s.add(a[j++]); best = Math.max(best, j - i); A.step(`From tree ${i}: ${j - i} fruits.`, A.arr('trees', a, { range: [i, j - 1], hl: j < a.length ? { [j]: 'bad' } : {} }), A.vars({ best })); });
  A.step(`At most ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Skip the front', '[1,2,3,2,2]', () => run([1, 2, 3, 2, 2]));
""",
        ),
        dict(
            name='Window with two types',
            idea='Two baskets mean two types: find the longest stretch of trees with at most two different fruits.',
            approach=r"""
**Longest window with at most two types.** Count the types in the window. When a third appears, drop trees from the left until one type is gone. The longest window seen is the answer.

* Time: **O(n)** — both ends only move right.
* Space: **O(1)** — at most three types are in the map at once.
""",
            code=r"""
class FruitIntoBaskets {
public:
    int totalFruit(const std::vector<int>& fruits) {
        MyHashMap<int, int> count;
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(fruits); ++right) {
            ++count[fruits[right]];
            while (std::ssize(count) > 2) {
                int f = fruits[left++];
                if ((--count[f]) == 0) count.erase(f);
            }
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const c = new Map(); let l = 0, best = 0; A.step('Extend to the right. With a third type, shrink from the left.', A.arr('trees', a));
  a.forEach((f, r) => { c.set(f, (c.get(f) || 0) + 1); let d = 0; while (c.size > 2) { const x = a[l++]; d++; c.set(x, c.get(x) - 1); if (!c.get(x)) c.delete(x); } best = Math.max(best, r - l + 1); A.step(`Pick type ${f}. ${d ? `A third type: drop ${d} tree${d > 1 ? 's' : ''} on the left. ` : ''}Window length ${r - l + 1}.`, A.arr('trees', a, { range: [l, r], hl: { [r]: 'cur' } }), A.map('baskets', c), A.vars({ best })); });
  A.step(`At most ${best} fruits.`, A.text('Result', best, 'ok'));
}
A.scenario('Skip the front', '[1,2,3,2,2]', () => run([1, 2, 3, 2, 2]));
A.scenario('Longer orchard', '11 trees', () => run([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]));
""",
        ),
    ],
)
