"""70. Climbing Stairs"""

PROBLEM = dict(
    num=70,
    slug='climbing-stairs',
    title='Climbing Stairs',
    diff='Easy',
    topic='1D DP',
    spec=r"""
You climb a staircase of `n` steps, taking 1 or 2 steps at a time. In how many distinct ways can you reach the top?

**Example**
```
n = 2 → 2 (1+1, 2),   n = 3 → 3 (1+1+1, 1+2, 2+1)
```

**Constraints**
* `1 <= n <= 45`
""",
    test=r"""
static ClimbingStairs solution;

static void counts(int n, int expected) { expectEqual(expected, solution.climbStairs(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 2);
    counts(3, 3);
    counts(5, 8);
    counts(45, 1836311903);
}
""",
    versions=[
        dict(
            name='Memoized recursion',
            idea='Recurse on n − 1 and n − 2, caching each answer so it is computed only once.',
            approach=r"""
**Top-down with a memo array.** `ways(n) = ways(n-1) + ways(n-2)`, storing results in `memo[n]`.

* Time: **O(n)** — each n is computed once.
* Space: **O(n)** — the memo array and the recursion stack.
""",
            code=r"""
class ClimbingStairs {
public:
    int climbStairs(int n) {
        std::vector<int> memo(n + 1);
        return ways(n, memo);
    }

private:
    int ways(int n, std::vector<int>& memo) {
        if (n <= 1) return 1;
        if (memo[n] == 0) memo[n] = ways(n - 1, memo) + ways(n - 2, memo);
        return memo[n];
    }
};
""",
            sc='n',
            trace=r"""
function run(n) {
  const memo = new Array(n + 1).fill(''), calls = [];
  const ways = k => { if (k <= 1) return 1; if (memo[k] !== '') { A.step(`ways(${k}) is cached: ${memo[k]}.`, A.arr('memo', memo, { hl: { [k]: 'alt' } }), A.stack('calls', calls)); return memo[k]; } calls.push(`ways(${k})`); const r = ways(k - 1) + ways(k - 2); memo[k] = r; calls.pop(); A.step(`ways(${k}) = ${r}. Store it.`, A.arr('memo', memo, { hl: { [k]: 'ok' } }), A.stack('calls', calls)); return r; };
  A.step(`Answer: ${ways(n)}.`, A.text('Result', memo[n], 'ok'));
}
A.scenario('n = 5', 'five steps', () => run(5));
""",
        ),
        dict(
            name='Two rolling variables',
            idea='ways(n) = ways(n − 1) + ways(n − 2): the last move was either one step or two.',
            approach=r"""
**Fibonacci recurrence.** `ways(1) = 1`, `ways(2) = 2`, and `ways(i) = ways(i-1) + ways(i-2)`. Only the last two values are needed.

* Time: **O(n)** — one loop.
* Space: **O(1)** — two variables.
""",
            code=r"""
class ClimbingStairs {
public:
    int climbStairs(int n) {
        int a = 1, b = 1;  // ways to reach step i-2 and i-1
        for (int i = 2; i <= n; ++i) {
            int c = a + b;
            a = b;
            b = c;
        }
        return b;
    }
};
""",
            trace=r"""
function run(n) {
  const ways = [1, 1];
  A.step('There is 1 way to stand on step 0 and 1 way to reach step 1. Each later step is reached from one or two steps below.', A.arr('ways', ways));
  for (let i = 2; i <= n; i++) { ways.push(ways[i - 1] + ways[i - 2]); A.step(`ways[${i}] = ways[${i - 1}] + ways[${i - 2}] = ${ways[i - 1]} + ${ways[i - 2]} = ${ways[i]}.`, A.arr('ways', ways, { hl: { [i]: 'ok', [i - 1]: 'sel', [i - 2]: 'sel' } })); }
  A.step(`There are ${ways[n]} ways to climb ${n} steps. Only the last two values were ever needed.`, A.text('Result', ways[n], 'ok'));
}
A.scenario('n = 6', 'six steps', () => run(6));
""",
        ),
    ],
)
