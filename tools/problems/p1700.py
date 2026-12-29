"""1700. Number of Students Unable to Eat Lunch"""

PROBLEM = dict(
    num=1700,
    slug='number-of-students-unable-to-eat-lunch',
    title='Number of Students Unable to Eat Lunch',
    diff='Easy',
    topic='Queue',
    spec=r"""
Students in a queue each prefer circular (`0`) or square (`1`) sandwiches; sandwiches are in a stack (`sandwiches[0]` on top). The front
student takes the top sandwich if they like it, otherwise goes to the back of the queue. This stops when nobody in the queue wants the top
sandwich. Return how many students cannot eat.

**Example**
```
students = [1,1,0,0],     sandwiches = [0,1,0,1]     → 0
students = [1,1,1,0,0,1], sandwiches = [1,0,0,0,1,1] → 3
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static StudentsUnableToEat solution;

TEST(examples) {
    expectEqual(0, solution.countStudents({1, 1, 0, 0}, {0, 1, 0, 1}));
    expectEqual(3, solution.countStudents({1, 1, 1, 0, 0, 1}, {1, 0, 0, 0, 1, 1}));
    expectEqual(1, solution.countStudents({0}, {1}));
}
""",
    versions=[
        dict(
            name='Simulate the queue',
            idea='Let the students go to the end until nobody wants the top sandwich.',
            approach=r"""
**Direct translation.** A counter tells how many students in a row have refused. If it reaches the length of the queue, nothing changes any more.

* Time: **O(n²)** — up to a full round per sandwich.
* Space: **O(n)** — the queue.
""",
            code=r"""
class StudentsUnableToEat {
public:
    int countStudents(const std::vector<int>& students, const std::vector<int>& sandwiches) {
        std::queue<int> queue;
        for (int s : students) queue.push(s);
        int top = 0, refused = 0;
        while (refused < std::ssize(queue)) {
            int student = queue.front();
            queue.pop();
            if (student == sandwiches[top]) {
                ++top;
                refused = 0;
            } else {
                queue.push(student);
                ++refused;
            }
        }
        return std::ssize(queue);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(S, W) {
  const Q = S.slice(); let t = 0, r = 0; A.step('0 and 1 are the two kinds of sandwiches.', A.arr('queue', Q, { noIdx: true }), A.arr('sandwiches', W)); while (r < Q.length) { const s = Q.shift(), o = s === W[t]; const w = W[t]; if (o) { t++; r = 0; } else { Q.push(s); r++; } A.step(o ? `The student wants ${s} and takes it.` : `The student wants ${s}, not ${w}, and goes to the end.`, A.arr('queue', Q, { noIdx: true, hl: o ? {} : { [Q.length - 1]: 'bad' } }), A.arr('sandwiches', W, { hl: { ...Object.fromEntries([...Array(t).keys()].map(i => [i, 'ok'])), ...(o ? {} : { [t]: 'cur' }) } }), A.vars({ refused: r })); } A.step(Q.length ? `All ${Q.length} have refused.` : 'Everybody has eaten.', A.text('Result', Q.length, 'ok'));
}
A.scenario('Some stay hungry', '[1,1,0] and [1,0,0]', () => run([1, 1, 0], [1, 0, 0]));
A.scenario('Everybody eats', '[1,1,0,0] and [0,1,0,1]', () => run([1, 1, 0, 0], [0, 1, 0, 1]));
""",
        ),
        dict(
            name='Count preferences',
            idea='Queue order does not matter: the line only stalls when nobody left wants the sandwich on top.',
            approach=r"""
**Counts suffice.** Students rotate freely, so the top sandwich is eventually taken if anyone still wants that type. Count students per
preference. For each sandwich from the top, if its count is zero, everyone left is stuck; otherwise decrement it.

* Time: **O(n)** — one pass to count and one over the sandwiches.
* Space: **O(1)**.
""",
            code=r"""
class StudentsUnableToEat {
public:
    int countStudents(const std::vector<int>& students, const std::vector<int>& sandwiches) {
        std::vector<int> want(2);
        for (int s : students) ++want[s];
        for (int i = 0; i < std::ssize(sandwiches); ++i) {
            if (want[sandwiches[i]] == 0) return std::ssize(sandwiches) - i;
            --want[sandwiches[i]];
        }
        return 0;
    }
};
""",
            trace=r"""
function run(students, sandwiches) {
  const want = [0, 0]; students.forEach(s => want[s]++);
  A.step('The queue keeps rotating, so only the counts of each preference matter.', A.arr('students', students), A.arr('sandwiches (top first)', sandwiches), A.vars({ 'want 0': want[0], 'want 1': want[1] }));
  for (let i = 0; i < sandwiches.length; i++) {
    const t = sandwiches[i];
    if (!want[t]) { A.step(`Nobody left wants sandwich type ${t}. The remaining ${sandwiches.length - i} students cannot eat.`, A.arr('sandwiches (top first)', sandwiches, { hl: { [i]: 'bad' } }), A.text('Result', sandwiches.length - i, 'bad')); return; }
    want[t]--;
    A.step(`Someone wants type ${t}: they take it.`, A.arr('sandwiches (top first)', sandwiches, { hl: { ...Object.fromEntries(Array.from({ length: i }, (_, k) => [k, 'dim'])), [i]: 'ok' } }), A.vars({ 'want 0': want[0], 'want 1': want[1] }));
  }
  A.step('Everyone ate.', A.text('Result', 0, 'ok'));
}
A.scenario('Stuck', '[1,1,1,0,0,1] / [1,0,0,0,1,1]', () => run([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]));
""",
        ),
    ],
)
