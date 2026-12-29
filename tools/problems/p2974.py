"""2974. Minimum Number Game"""

PROBLEM = dict(
    num=2974,
    slug='minimum-number-game',
    title='Minimum Number Game',
    diff='Easy',
    topic='Sorting',
    spec=r"""
In every round, Alice removes the smallest number, then Bob removes the next smallest one. After that, Bob appends his number to `arr` first, then Alice appends hers. This goes on until `nums` is empty. Return `arr`.

**Example**
```
[5,4,2,3] → [3,2,5,4]
[2,5]     → [5,2]
```

**Constraints**
* `2 <= n <= 100`, `n` even
""",
    test=r"""
static NumberGame solution;

TEST(examples) {
    expectEqual({3, 2, 5, 4}, solution.numberGame({5, 4, 2, 3}));
    expectEqual({5, 2}, solution.numberGame({2, 5}));
    expectEqual({1, 1, 2, 2}, solution.numberGame({2, 1, 2, 1}));
}
""",
    versions=[
        dict(
            name='Search the smallest number each time',
            idea='Play the game as described.',
            approach=r"""
**Simulation.** Every move looks through all numbers that are still there. A used number is marked with the largest `int`.

* Time: **O(n²)** — one search per move.
* Space: **O(n)** — copy and result.
""",
            code=r"""
class NumberGame {
public:
    std::vector<int> numberGame(const std::vector<int>& nums) {
        std::vector<int> left = nums;
        std::vector<int> arr(nums.size());
        for (int i = 0; i < std::ssize(arr); i += 2) {
            int alice = removeSmallest(left), bob = removeSmallest(left);
            arr[i] = bob;
            arr[i + 1] = alice;
        }
        return arr;
    }

private:
    int removeSmallest(std::vector<int>& left) {
        int best = 0;
        for (int i = 1; i < std::ssize(left); ++i)
            if (left[i] < left[best]) best = i;
        int value = left[best];
        left[best] = INT_MAX;
        return value;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); const R = []; A.step('Nobody has moved yet.', A.arr('nums', a), A.arr('arr', R)); const take = w => { const v = a.filter(x => x !== '–'), m = Math.min(...v), i = a.indexOf(m); A.step(`${w} finds the smallest number ${m}.`, A.arr('nums', a, { hl: { [i]: w === 'Alice' ? 'cur' : 'alt' } }), A.arr('arr', R)); a[i] = '–'; return m; }; while (a.some(x => x !== '–')) { const x = take('Alice'), y = take('Bob'); R.push(y, x); A.step(`Append ${y}, then ${x}.`, A.arr('nums', a), A.arr('arr', R, { hl: { [R.length - 1]: 'ok', [R.length - 2]: 'ok' } })); } A.step('All numbers are used.', A.arr('Result', R));
}
A.scenario('Two rounds', '[5,4,2,3]', () => run([5, 4, 2, 3]));
""",
        ),
        dict(
            name='Sort and swap pairs',
            idea='Each round takes the two smallest numbers and writes them in reverse order.',
            approach=r"""
**The rounds are neighbouring pairs.** After sorting, round `i` uses the numbers at `2i` and `2i + 1`. Swapping the two gives the order of the result.

* Time: **O(n log n)** — sorting, then one pass.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class NumberGame {
public:
    std::vector<int> numberGame(const std::vector<int>& nums) {
        std::vector<int> arr = nums;
        std::sort(arr.begin(), arr.end());
        for (int i = 0; i < std::ssize(arr); i += 2) {
            std::swap(arr[i], arr[i + 1]);
        }
        return arr;
    }
};
""",
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), H = {}; A.step('The numbers.', A.arr('nums', a)); A.step('Sort them. Each neighbouring pair is one round.', A.arr('arr', s)); for (let i = 0; i < s.length; i += 2) { const [x, y] = [s[i], s[i + 1]]; A.step(`Alice removes ${x}, Bob removes ${y}.`, A.arr('arr', s, { hl: { ...H, [i]: 'cur', [i + 1]: 'alt' } })); s[i] = y; s[i + 1] = x; H[i] = H[i + 1] = 'ok'; A.step(`Bob writes ${y} first, then Alice writes ${x}.`, A.arr('arr', s, { hl: H })); } A.step('All numbers are used.', A.arr('Result', s));
}
A.scenario('Two rounds', '[5,4,2,3]', () => run([5, 4, 2, 3]));
A.scenario('Three rounds', '[7,1,9,3,8,2]', () => run([7, 1, 9, 3, 8, 2]));
""",
        ),
    ],
)
