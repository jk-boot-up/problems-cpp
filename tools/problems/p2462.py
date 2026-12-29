"""2462. Total Cost to Hire K Workers"""

PROBLEM = dict(
    num=2462,
    slug='total-cost-to-hire-k-workers',
    title='Total Cost to Hire K Workers',
    diff='Medium',
    topic='Heap',
    spec=r"""
Hire exactly `k` workers in `k` sessions. In each session, choose the cheapest worker among the first `candidates` and the last `candidates`
remaining workers (ties go to the smaller index). Return the total cost.

**Example**
```
costs = [17,12,10,2,7,2,11,20,8], k = 3, candidates = 4 → 11
costs = [1,2,4,1], k = 3, candidates = 3               → 4
```

**Constraints**
* `1 <= k, candidates <= costs.length <= 10^5`
""",
    test=r"""
static TotalCostToHire solution;

TEST(examples) {
    expectEqual(11, solution.totalCost({17, 12, 10, 2, 7, 2, 11, 20, 8}, 3, 4));
    expectEqual(4, solution.totalCost({1, 2, 4, 1}, 3, 3));
}
""",
    versions=[
        dict(
            name='Search the candidates each time',
            idea='Go through both ends of the list for every hire.',
            approach=r"""
**Direct simulation.** Read the first and the last `candidates` workers and take the cheapest one. Comparing with "less than" from left to right chooses the smaller index for equal costs. The list closes the gap by itself.

* Time: **O(k · n)** — each round reads the candidates and moves the list.
* Space: **O(n)** — the list.
""",
            code=r"""
class TotalCostToHire {
public:
    long long totalCost(const std::vector<int>& costs, int k, int candidates) {
        std::vector<int> workers = costs;
        long long total = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < std::ssize(workers); ++i) {
                bool candidate = i < candidates || i >= std::ssize(workers) - candidates;
                if (candidate && workers[i] < workers[best]) best = i;
            }
            total += workers[best];
            workers.erase(workers.begin() + best);
        }
        return total;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(W, k, c) {
  W = W.slice(); let t = 0; const n = k; A.step(`Hire ${k} workers from the first and the last ${c}.`, A.arr('costs', W)); for (let r = 1; r <= n; r++) { let b = 0; const H = {}; W.forEach((x, i) => { if (i < c || i >= W.length - c) { H[i] = 'sel'; if (x < W[b]) b = i; } }); t += W[b]; A.step(`Round ${r}: the cheapest candidate costs ${W[b]}.`, A.arr('costs', W, { hl: { ...H, [b]: 'ok' } }), A.vars({ total: t })); W.splice(b, 1); A.step(`${W.length} worker${W.length === 1 ? ' is' : 's are'} left.`, A.arr('costs', W), A.vars({ total: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Nine workers', 'k = 3, candidates = 4', () => run([17, 12, 10, 2, 7, 2, 11, 20, 8], 3, 4));
A.scenario('Few workers', '[1,2,4,1], k = 3, candidates = 3', () => run([1, 2, 4, 1], 3, 3));
""",
        ),
        dict(
            name='Two heaps from both ends',
            idea='Two min-heaps hold the first and last `candidates` workers; each round hire the cheaper top and refill that side.',
            approach=r"""
**Two heaps + two pointers.** Fill `left` with the first `candidates` and `right` with the last (without overlap). Each session, take the
smaller top (left on ties, since it has the smaller index) and refill that heap from its pointer if workers remain between the pointers.

* Time: **O((k + candidates) log candidates)** — heap operations.
* Space: **O(candidates)** — the two heaps.
""",
            code=r"""
class TotalCostToHire {
public:
    long long totalCost(const std::vector<int>& costs, int k, int candidates) {
        std::priority_queue<int, std::vector<int>, std::greater<>> left;
        std::priority_queue<int, std::vector<int>, std::greater<>> right;
        int lo = 0, hi = std::ssize(costs) - 1;
        long long total = 0;
        for (int session = 0; session < k; ++session) {
            while (std::ssize(left) < candidates && lo <= hi) left.push(costs[lo++]);
            while (std::ssize(right) < candidates && lo <= hi) right.push(costs[hi--]);
            int a = left.empty() ? INT_MAX : left.top();
            int b = right.empty() ? INT_MAX : right.top();
            if (a <= b) {
                total += left.top();
                left.pop();
            } else {
                total += right.top();
                right.pop();
            }
        }
        return total;
    }
};
""",
            trace=r"""
function run(c, k, cand) {
  const L = [], R = []; let lo = 0, hi = c.length - 1, total = 0; const hired = {};
  for (let s = 0; s < k; s++) {
    while (L.length < cand && lo <= hi) L.push([c[lo], lo++]);
    while (R.length < cand && lo <= hi) R.push([c[hi], hi--]);
    L.sort((x, y) => x[0] - y[0] || x[1] - y[1]); R.sort((x, y) => x[0] - y[0] || x[1] - y[1]);
    const a = L[0] ? L[0][0] : Infinity, b = R[0] ? R[0][0] : Infinity;
    const [cost, idx] = a <= b ? L.shift() : R.shift(); total += cost; hired[idx] = 'ok';
    A.step(`Session ${s + 1}: the cheapest of the front group is ${a === Infinity ? '—' : a}, of the back group ${b === Infinity ? '—' : b}. Hire worker ${idx} for ${cost}. Total ${total}.`, A.arr('costs', c, { hl: { ...Object.fromEntries(L.map(([, i]) => [i, 'sel'])), ...Object.fromEntries(R.map(([, i]) => [i, 'alt'])), ...hired, [idx]: 'cur' } }), A.vars({ total }));
  }
  A.step(`Total cost: ${total}.`, A.text('Result', total, 'ok'));
}
A.scenario('k = 3, candidates = 4', 'costs = [17,12,10,2,7,2,11,20,8]', () => run([17, 12, 10, 2, 7, 2, 11, 20, 8], 3, 4));
""",
        ),
    ],
)
