"""384. Shuffle an Array"""

PROBLEM = dict(
    num=384,
    slug='shuffle-an-array',
    title='Shuffle an Array',
    diff='Medium',
    topic='Randomized',
    spec=r"""
Implement `ShuffleArray`:

* `ShuffleArray(vector<int> nums)`
* `vector<int> reset()` — the original array.
* `vector<int> shuffle()` — a random permutation; all `n!` permutations equally likely.

**Example**
```
nums = [1,2,3]
shuffle() → e.g. [3,1,2], reset() → [1,2,3], shuffle() → e.g. [1,3,2]
```

**Constraints**
* `1 <= nums.length <= 50`, values unique
""",
    test=r"""
TEST(resetAndPermutation) {
    ShuffleArray solution({1, 2, 3, 4, 5});
    std::vector<int> sorted = solution.shuffle();
    std::sort(sorted.begin(), sorted.end());
    expectEqual({1, 2, 3, 4, 5}, sorted);
    expectEqual({1, 2, 3, 4, 5}, solution.reset());
}

TEST(allPermutationsEquallyLikely) {
    ShuffleArray solution({1, 2, 3}, std::mt19937(1));
    std::map<std::vector<int>, int> seen;
    const int draws = 60'000;
    for (int i = 0; i < draws; ++i) ++seen[solution.shuffle()];
    expectEqual(6, std::ssize(seen));
    for (const auto& [permutation, count] : seen) expectNear(draws / 6.0, count, draws * 0.01);
}
""",
    versions=[
        dict(
            name='Draw from a list',
            idea='Take a random number out of the remaining ones each time.',
            approach=r"""
**Drawing lots.** Each remaining number has the same chance, so all orders are equally likely. Removing from the middle of a list moves the numbers behind it.

* Time: **O(n²)** — for `shuffle`, up to `n` moves per draw; `reset` takes O(n).
* Space: **O(n)** — list and result.
""",
            code=r"""
class ShuffleArray {
    std::vector<int> original;
    std::mt19937 rnd;

public:
    explicit ShuffleArray(const std::vector<int>& nums, std::mt19937 rnd = std::mt19937(std::random_device{}()))
        : original(nums), rnd(rnd) {}

    std::vector<int> reset() { return original; }

    std::vector<int> shuffle() {
        std::vector<int> rest = original, out;
        while (!rest.empty()) {
            int i = std::uniform_int_distribution<int>(0, std::ssize(rest) - 1)(rnd);
            out.push_back(rest[i]);
            rest.erase(rest.begin() + i);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, D) {
  const R = a.slice(), O = []; A.step('All numbers are still in the list.', A.arr('rest', R)); D.forEach(d => { const x = R[d]; A.step(`Draw one of ${R.length}: index ${d}, the number ${x}.`, A.arr('rest', R, { hl: { [d]: 'cur' } }), A.arr('result', O)); R.splice(d, 1); O.push(x); A.step(`Remove ${x} from the list.`, A.arr('rest', R), A.arr('result', O, { hl: { [O.length - 1]: 'ok' } })); }); A.step('Every order had the same chance.', A.arr('Result', O));
}
A.scenario('Five numbers', 'drawn indices 3, 0, 2, 1, 0', () => run([1, 2, 3, 4, 5], [3, 0, 2, 1, 0]));
""",
        ),
        dict(
            name='Fisher–Yates shuffle',
            idea='Fisher–Yates: fill positions from the end, each with a random pick from the not-yet-placed prefix.',
            approach=r"""
**Fisher–Yates.** For `i` from `n - 1` down to 1, swap `a[i]` with `a[j]` for a uniform `j` in `0..i`. Every element is equally likely to
land in position `i`, and the rest is shuffled the same way, giving `n · (n-1) · … · 1` equally likely outcomes.

* Time: **O(n)** — per shuffle.
* Space: **O(n)** — the original copy.
""",
            code=r"""
class ShuffleArray {
    std::vector<int> original;
    std::mt19937 rnd;

public:
    explicit ShuffleArray(const std::vector<int>& nums, std::mt19937 rnd = std::mt19937(std::random_device{}()))
        : original(nums), rnd(rnd) {}

    std::vector<int> reset() { return original; }

    std::vector<int> shuffle() {
        std::vector<int> a = original;
        for (int i = std::ssize(a) - 1; i > 0; --i) {
            int j = std::uniform_int_distribution<int>(0, i)(rnd);
            std::swap(a[i], a[j]);
        }
        return a;
    }
};
""",
            trace=r"""
function run(nums) {
  let seed = 11; const rand = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % k; };
  const a = nums.slice(), done = {};
  A.step('Fill positions from the right. Each one gets a random element from the part not placed yet.', A.arr('array', a));
  for (let i = a.length - 1; i > 0; i--) {
    const j = rand(i + 1);
    A.step(`Position ${i}: pick j uniformly from 0..${i} → ${j}.`, A.arr('array', a, { hl: { ...done, [j]: 'cur', [i]: 'alt' }, range: [0, i] }));
    [a[i], a[j]] = [a[j], a[i]]; done[i] = 'ok';
    A.step(`Swap: ${a[i]} is now fixed at position ${i}.`, A.arr('array', a, { hl: done }));
  }
  done[0] = 'ok';
  A.step(`Shuffled: [${a}]. Each of the ${nums.length}! orders had the same chance.`, A.arr('array', a, { hl: done }));
}
A.scenario('Five numbers', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
