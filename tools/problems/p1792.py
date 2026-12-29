"""1792. Maximum Average Pass Ratio"""

PROBLEM = dict(
    num=1792,
    slug='maximum-average-pass-ratio',
    title='Maximum Average Pass Ratio',
    diff='Medium',
    topic='Heap',
    spec=r"""
Class `i` has `total` students, of whom `pass` will pass. Assign `extraStudents` additional students who surely pass, so that the average pass ratio of all classes is as large as possible. Return this average.

**Example**
```
[[1,2],[3,5],[2,2]], extra = 2 → 0.78333
[[2,4],[3,9],[4,5],[2,10]], extra = 4 → 0.53485
```

**Constraints**
* up to `10^5` classes and extra students
""",
    test=r"""
static AveragePassRatio solution;

TEST(examples) {
    expectNear(0.78333, solution.maxAverageRatio({{1, 2}, {3, 5}, {2, 2}}, 2), 1e-5);
    expectNear(0.53485, solution.maxAverageRatio({{2, 4}, {3, 9}, {4, 5}, {2, 10}}, 4), 1e-5);
    expectNear(1.0, solution.maxAverageRatio({{3, 3}}, 5), 1e-5);
}
""",
    versions=[
        dict(
            name='Compare all classes each time',
            idea='Search the largest gain in a loop for every student.',
            approach=r"""
**Without a heap.** The same greedy choice, but every student looks at all classes.

* Time: **O(n · e)** — one search per extra student.
* Space: **O(n)** — copies of the class values.
""",
            code=r"""
class AveragePassRatio {
public:
    double maxAverageRatio(const std::vector<std::vector<int>>& classes, int extraStudents) {
        int n = std::ssize(classes);
        std::vector<double> pass(n);
        std::vector<double> total(n);
        for (int i = 0; i < n; ++i) {
            pass[i] = classes[i][0];
            total[i] = classes[i][1];
        }
        while (extraStudents-- > 0) {
            int best = 0;
            double most = -1;
            for (int i = 0; i < n; ++i) {
                double gain = (pass[i] + 1) / (total[i] + 1) - pass[i] / total[i];
                if (gain > most) {
                    most = gain;
                    best = i;
                }
            }
            ++pass[best];
            ++total[best];
        }
        double sum = 0;
        for (int i = 0; i < n; ++i) sum += pass[i] / total[i];
        return sum / n;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(C, e) {
  C = C.map(c => c.slice()); const g = ([p, t]) => (p + 1) / (t + 1) - p / t, f = x => +x.toFixed(4); A.step('Compute the gain of every class for each student.', A.arr('classes: pass/total', C.map(c => c.join('/')))); for (let s = 1; s <= e; s++) { const G = C.map(g), i = G.indexOf(Math.max(...G)); A.step(`The largest gain is ${f(G[i])} in class ${i}.`, A.arr('classes: pass/total', C.map(c => c.join('/')), { hl: { [i]: 'cur' } }), A.arr('gain', G.map(f), { hl: { [i]: 'ok' } })); C[i][0]++; C[i][1]++; A.step(`One more student for class ${i}.`, A.arr('classes: pass/total', C.map(c => c.join('/')), { hl: { [i]: 'ok' } }), A.vars({ left: e - s })); } const v = f(C.reduce((s, c) => s + c[0] / c[1], 0) / C.length); A.step(`Average ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Three classes', '2 extra students', () => run([[1, 2], [3, 5], [2, 2]], 2));
""",
        ),
        dict(
            name='Heap by gain',
            idea='Each extra student goes to the class where the ratio grows the most.',
            approach=r"""
**Greedy with falling gains.** One more student raises the ratio of a class by `(p+1)/(t+1) - p/t`. This gain gets smaller with every student in the same class, so always taking the largest gain is the best choice. A heap finds this class and takes it back with its new values.

* Time: **O((n + e) log n)** — `e` extra students.
* Space: **O(n)** — the heap.
""",
            code=r"""
class AveragePassRatio {
    struct Class {
        double gain;  // how much one more passing student raises the ratio
        double pass;
        double total;

        Class(double pass, double total) : gain((pass + 1) / (total + 1) - pass / total), pass(pass), total(total) {}

        bool operator<(const Class& o) const { return gain < o.gain; }
    };

public:
    double maxAverageRatio(const std::vector<std::vector<int>>& classes, int extraStudents) {
        std::priority_queue<Class> heap;  // largest gain on top
        for (const std::vector<int>& c : classes) heap.emplace(c[0], c[1]);
        while (extraStudents-- > 0) {
            Class best = heap.top();
            heap.pop();
            heap.emplace(best.pass + 1, best.total + 1);
        }
        double sum = 0;
        for (; !heap.empty(); heap.pop()) sum += heap.top().pass / heap.top().total;
        return sum / static_cast<double>(classes.size());
    }
};
""",
            trace=r"""
function run(C, e) {
  C = C.map(c => c.slice()); const g = ([p, t]) => (p + 1) / (t + 1) - p / t, f = x => +x.toFixed(4), avg = () => C.reduce((s, c) => s + c[0] / c[1], 0) / C.length; const V = i => { const H = C.map((c, j) => [g(c), j]).sort((a, b) => b[0] - a[0]); return [A.arr('classes: pass/total', C.map(c => c.join('/')), { hl: { [i]: 'ok' } }), A.arr('heap: gain of class', H.map(h => `${f(h[0])} of ${h[1]}`), { noIdx: true, hl: { 0: 'cur' } }), A.vars({ average: f(avg()) })]; }; A.step(`${e} extra student${e > 1 ? 's' : ''}. The heap is ordered by gain.`, V(-1)); for (let s = 1; s <= e; s++) { const G = C.map(g), i = G.indexOf(Math.max(...G)), o = C[i].join('/'); C[i][0]++; C[i][1]++; A.step(`Class ${i} gains the most: ${o} becomes ${C[i].join('/')}.`, V(i)); } A.step('Add up all ratios.', A.arr('ratios', C.map(c => f(c[0] / c[1])))); A.step(`Average ${f(avg())}.`, A.text('Result', f(avg()), 'ok'));
}
A.scenario('Three classes', '2 extra students', () => run([[1, 2], [3, 5], [2, 2]], 2));
A.scenario('Four classes', '4 extra students', () => run([[2, 4], [3, 9], [4, 5], [2, 10]], 4));
""",
        ),
    ],
)
