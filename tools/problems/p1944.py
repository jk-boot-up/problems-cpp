"""1944. Number of Visible People in a Queue"""

PROBLEM = dict(
    num=1944,
    slug='number-of-visible-people-in-a-queue',
    title='Number of Visible People in a Queue',
    diff='Hard',
    topic='Monotonic Stack',
    spec=r"""
People with distinct `heights` stand in a queue. Person `i` sees person `j > i` if everyone between them is shorter than both. Return how many people each one sees
to their right.

**Example**
```
[10,6,8,5,11,9] → [3,1,2,1,1,0]
[5,1,2,3,10]    → [4,1,1,1,0]
```

**Constraints**
* `1 <= n <= 10^5`, heights are distinct
""",
    test=r"""
static VisiblePeopleInQueue solution;

TEST(examples) {
    expectEqual({3, 1, 2, 1, 1, 0}, solution.canSeePersonsCount({10, 6, 8, 5, 11, 9}));
    expectEqual({4, 1, 1, 1, 0}, solution.canSeePersonsCount({5, 1, 2, 3, 10}));
    expectEqual({0}, solution.canSeePersonsCount({4}));
    expectEqual({1, 1, 0}, solution.canSeePersonsCount({3, 2, 1}));
}
""",
    versions=[
        dict(
            name='Look right from everyone',
            idea='For each person walk to the right, counting everyone taller than all people passed so far.',
            approach=r"""
**Simulate looking.** Keep the tallest height between. Person `j` is visible if taller than that; stop after the first person taller than the viewer.

* Time: **O(n²)** — one walk per person.
* Space: **O(1)** — besides the answer.
""",
            code=r"""
class VisiblePeopleInQueue {
public:
    std::vector<int> canSeePersonsCount(const std::vector<int>& heights) {
        int n = std::ssize(heights);
        std::vector<int> seen(n);
        for (int i = 0; i < n; ++i) {
            int tallest = 0;
            for (int j = i + 1; j < n && tallest < heights[i]; ++j) {
                if (heights[j] > tallest) {
                    ++seen[i];
                    tallest = heights[j];
                }
            }
        }
        return seen;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(h) {
  const ans = []; A.step('Everyone looks to the right until someone taller blocks the view.', A.arr('heights', h));
  h.forEach((x, i) => { let t = 0; const hl = { [i]: 'cur' }; let c = 0; for (let j = i + 1; j < h.length && t < x; j++) if (h[j] > t) { t = h[j]; hl[j] = 'ok'; c++; } else hl[j] = 'bad'; ans.push(c); A.step(`${x} sees ${c} ${c === 1 ? 'person' : 'people'}. Red ones are hidden.`, A.arr('heights', h, { hl }), A.arr('answer', ans)); });
  A.step(`Answer: [${ans}].`, A.arr('Result', ans));
}
A.scenario('LeetCode example', '[10,6,8,5,11,9]', () => run([10, 6, 8, 5, 11, 9]));
""",
        ),
        dict(
            name='Monotonic stack from the right',
            idea='Going from right to left, keep only people who are not hidden behind someone taller.',
            approach=r"""
**Who is still visible?** Scan from the right with a stack whose top is the nearest person. The current person sees everyone shorter on the stack, one after another, and
those become hidden for people further left, so pop them. If someone taller remains, that person is seen too and blocks the rest.

* Time: **O(n)** — each person is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class VisiblePeopleInQueue {
public:
    std::vector<int> canSeePersonsCount(const std::vector<int>& heights) {
        int n = std::ssize(heights), top = -1;
        std::vector<int> seen(n);
        std::vector<int> stack(n);
        for (int i = n - 1; i >= 0; --i) {
            while (top >= 0 && stack[top] < heights[i]) {
                --top;
                ++seen[i];
            }
            if (top >= 0) ++seen[i];
            stack[++top] = heights[i];
        }
        return seen;
    }
};
""",
            trace=r"""
function run(h) {
  const st = [], ans = new Array(h.length).fill('·'); A.step('Go from right to left. The stack holds the people who can still be seen.', A.arr('heights', h), A.stack('stack', st));
  for (let i = h.length - 1; i >= 0; i--) { const p = []; while (st.length && st.at(-1) < h[i]) p.push(st.pop()); const t = st.at(-1); ans[i] = p.length + (t ? 1 : 0); st.push(h[i]); A.step(`${h[i]} sees ${[...p, ...(t ? [t] : [])].join(', ') || 'nobody'}${t ? `; ${t} is taller and blocks the rest` : ''}.`, A.arr('heights', h, { hl: { [i]: 'cur', ...Object.fromEntries(p.map(x => [h.indexOf(x), 'ok'])), ...(t ? { [h.indexOf(t)]: 'alt' } : {}) } }), A.stack('stack', st), A.arr('answer', ans)); }
  A.step(`Answer: [${ans}].`, A.arr('Result', ans));
}
A.scenario('LeetCode example', '[10,6,8,5,11,9]', () => run([10, 6, 8, 5, 11, 9]));
A.scenario('Rising heights', '[5,1,2,3,10]', () => run([5, 1, 2, 3, 10]));
""",
        ),
    ],
)
