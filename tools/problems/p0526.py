"""526. Beautiful Arrangement"""

PROBLEM = dict(
    num=526,
    slug='beautiful-arrangement',
    title='Beautiful Arrangement',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Count the permutations of `1 … n` in which for every position `i` (from 1) either `perm[i]` is divisible by `i` or `i` is divisible by `perm[i]`.

**Example**
```
n = 2 → 2
n = 1 → 1
```

**Constraints**
* `1 <= n <= 15`
""",
    test=r"""
static BeautifulArrangement solution;

TEST(examples) {
    expectEqual(2, solution.countArrangement(2));
    expectEqual(1, solution.countArrangement(1));
    expectEqual(3, solution.countArrangement(3));
    expectEqual(8, solution.countArrangement(4));
    expectEqual(24679, solution.countArrangement(15));
}
""",
    versions=[
        dict(
            name='Backtracking from the back',
            idea='Fill the positions from the last one, where the fewest numbers fit.',
            approach=r"""
**Swap in the array.** Position `i` tries every number still in the front part by swapping it there. High positions have few divisors and multiples, so wrong branches end early.

* Time: **O(k)** — `k` is the number of partial arrangements visited, far below n!.
* Space: **O(n)** — array and recursion.
""",
            code=r"""
class BeautifulArrangement {
public:
    int countArrangement(int n) {
        std::vector<int> numbers(n + 1);
        for (int i = 1; i <= n; ++i) numbers[i] = i;
        return fill(numbers, n);
    }

private:
    int fill(std::vector<int>& a, int position) {
        if (position < 2) return 1;
        int ways = 0;
        for (int i = 1; i <= position; ++i) {
            if (a[i] % position != 0 && position % a[i] != 0) continue;
            swap(a, i, position);
            ways += fill(a, position - 1);
            swap(a, i, position);
        }
        return ways;
    }

    void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  const a = [...Array(n).keys()].map(i => i + 1); let k = 0; A.step('Fill the positions from the last to the first.', A.arr('numbers (position 1 first)', a, { noIdx: true })); (function f(p) { if (p < 2) { k++; A.step(`Position 1 takes anything: arrangement ${a.join(', ')}.`, A.arr('numbers (position 1 first)', a, { noIdx: true, hl: Object.fromEntries(a.map((_, i) => [i, 'ok'])) }), A.vars({ count: k })); return; } for (let i = 1; i <= p; i++) { const x = a[i - 1], o = x % p === 0 || p % x === 0; if (!o) continue; [a[i - 1], a[p - 1]] = [a[p - 1], a[i - 1]]; A.step(`Position ${p} takes ${x}.`, A.arr('numbers (position 1 first)', a, { noIdx: true, hl: { ...Object.fromEntries(a.map((_, j) => [j, j >= p ? 'sel' : ''])), [p - 1]: 'cur' } }), A.vars({ count: k })); f(p - 1); [a[i - 1], a[p - 1]] = [a[p - 1], a[i - 1]]; } })(n); A.step(`${k} arrangements.`, A.text('Result', k, 'ok'));
}
A.scenario('Four numbers', 'n = 4', () => run(4));
""",
        ),
        dict(
            name='Bit mask DP',
            idea='Which numbers are used tells how many positions are filled, so the set alone is the state.',
            approach=r"""
**Sets as numbers.** `ways[set]` is the number of ways to fill the first `|set|` positions with exactly these numbers. The next position is `|set| + 1`; add every unused number that fits there. Going through the sets in increasing order handles all smaller sets first.

* Time: **O(n · 2^n)** — each set with each number.
* Space: **O(2^n)** — one value per set.
""",
            code=r"""
class BeautifulArrangement {
public:
    int countArrangement(int n) {
        std::vector<int> ways(1 << n);
        ways[0] = 1;
        for (int set = 0; set < std::ssize(ways); ++set) {
            if (ways[set] == 0) continue;
            int position = std::popcount(static_cast<unsigned>(set)) + 1;
            for (int x = 1; x <= n; ++x)
                if (((set >> (x - 1)) & 1) == 0 && (x % position == 0 || position % x == 0))
                    ways[set | (1 << (x - 1))] += ways[set];
        }
        return ways.back();
    }
};
""",
            trace=r"""
function run(n) {
  const w = new Array(1 << n).fill(0), N = s => [...Array(n).keys()].filter(i => s >> i & 1).map(i => i + 1).join(',') || '∅'; w[0] = 1; const V = hl => A.map('ways by set of used numbers', Object.fromEntries(w.map((x, s) => [N(s), x]).filter(e => e[1])), { hl }); A.step('Nothing is placed: one way.', V('∅')); for (let s = 0; s < w.length - 1; s++) { if (!w[s]) continue; const p = [...Array(n).keys()].filter(i => s >> i & 1).length + 1, f = []; for (let x = 1; x <= n; x++) if (!(s >> x - 1 & 1) && (x % p === 0 || p % x === 0)) { w[s | 1 << x - 1] += w[s]; f.push(x); } A.step(`Used {${N(s)}}: position ${p} can take ${f.join(', ') || 'nothing'}.`, V(N(s))); } A.step(`All numbers are placed in ${w.at(-1)} ways.`, A.text('Result', w.at(-1), 'ok'));
}
A.scenario('Three numbers', 'n = 3', () => run(3));
A.scenario('Four numbers', 'n = 4', () => run(4));
""",
        ),
    ],
)
