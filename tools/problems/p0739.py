"""739. Daily Temperatures"""

PROBLEM = dict(
    num=739,
    slug='daily-temperatures',
    title='Daily Temperatures',
    diff='Medium',
    topic='Stack',
    spec=r"""
For each day, return how many days you must wait for a **warmer** temperature (0 if none).

**Example**
```
[73,74,75,71,69,72,76,73] → [1,1,4,2,1,1,0,0]
```

**Constraints**
* `1 <= n <= 10^5`; `30 <= temperatures[i] <= 100`
""",
    test=r"""
static DailyTemperatures solution;

TEST(examples) {
    expectEqual({1, 1, 4, 2, 1, 1, 0, 0}, solution.dailyTemperatures({73, 74, 75, 71, 69, 72, 76, 73}));
    expectEqual({1, 1, 1, 0}, solution.dailyTemperatures({30, 40, 50, 60}));
}
""",
    versions=[
        dict(
            name='Look ahead from each day',
            idea='Go forward until a warmer day appears.',
            approach=r"""
**Brute force.** For falling temperatures, every day looks at all later ones.

* Time: **O(n²)** — up to `n` steps per day.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class DailyTemperatures {
public:
    std::vector<int> dailyTemperatures(const std::vector<int>& temperatures) {
        int n = std::ssize(temperatures);
        std::vector<int> wait(n);
        for (int day = 0; day < n; ++day) {
            int next = day + 1;
            while (next < n && temperatures[next] <= temperatures[day]) ++next;
            if (next < n) wait[day] = next - day;
        }
        return wait;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const n = a.length, R = a.map(() => ''); A.step('Search the next warmer day for each day.', A.arr('temperatures', a)); a.forEach((x, i) => { let j = i + 1; while (j < n && a[j] <= x) j++; R[i] = j < n ? j - i : 0; A.step(j < n ? `Day ${i} with ${x}: day ${j} is warmer, wait ${j - i}.` : `Day ${i} with ${x}: no warmer day follows.`, A.arr('temperatures', a, { range: [i, Math.min(j, n - 1)], hl: { [i]: 'cur', [j]: 'ok' } }), A.arr('wait', R, { hl: { [i]: 'ok' } })); }); A.step('All days.', A.arr('Result', R));
}
A.scenario('Eight days', '73, 74, 75, 71, 69, 72, 76, 73', () => run([73, 74, 75, 71, 69, 72, 76, 73]));
A.scenario('Getting colder', '60, 50, 40, 70', () => run([60, 50, 40, 70]));
""",
        ),
        dict(
            name='Monotonic stack',
            idea='A stack holds days still waiting for a warmer day; each new day resolves all colder days on the stack.',
            approach=r"""
**Decreasing stack of indices.** For each day `i`, while today is warmer than the day on top of the stack, pop it and set
`answer[top] = i - top`. Then push `i`.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class DailyTemperatures {
public:
    std::vector<int> dailyTemperatures(const std::vector<int>& temperatures) {
        std::vector<int> answer(temperatures.size());
        std::stack<int> stack;
        for (int i = 0; i < std::ssize(temperatures); ++i) {
            while (!stack.empty() && temperatures[stack.top()] < temperatures[i]) {
                int j = stack.top();
                stack.pop();
                answer[j] = i - j;
            }
            stack.push(i);
        }
        return answer;
    }
};
""",
            trace=r"""
function run(t) {
  const ans = new Array(t.length).fill(''), st = [];
  A.step('The stack holds days still waiting for a warmer day.', A.arr('temperatures', t), A.arr('answer', ans));
  t.forEach((x, i) => {
    const res = [];
    while (st.length && t[st[st.length - 1]] < x) { const j = st.pop(); ans[j] = i - j; res.push(j); }
    st.push(i);
    A.step(res.length ? `Day ${i} (${x}) is warmer than day${res.length > 1 ? 's' : ''} ${res.join(', ')}. Their wait ends now.` : `Day ${i} (${x}) warms nobody on the stack. It waits too.`, A.arr('temperatures', t, { hl: { [i]: 'cur', ...Object.fromEntries(res.map(j => [j, 'ok'])) } }), A.stack('waiting days', st.map(j => `${j}:${t[j]}`)), A.arr('answer', ans, { hl: Object.fromEntries(res.map(j => [j, 'ok'])) }));
  });
  st.forEach(j => (ans[j] = 0));
  A.step('Days left on the stack never get warmer: their answer is 0.', A.arr('answer', ans));
}
A.scenario('Classic', '[73,74,75,71,69,72,76,73]', () => run([73, 74, 75, 71, 69, 72, 76, 73]));
""",
        ),
    ],
)
