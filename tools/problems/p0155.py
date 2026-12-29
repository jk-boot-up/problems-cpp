"""155. Min Stack"""

PROBLEM = dict(
    num=155,
    slug='min-stack',
    title='Min Stack',
    diff='Medium',
    topic='Stack',
    spec=r"""
Design a stack that supports `push(val)`, `pop()`, `top()` and `getMin()` (the smallest element in the stack), each in **O(1)** time.
`pop`, `top` and `getMin` are only called on a non-empty stack.

**Example**
```
push(-2), push(0), push(-3)
getMin() → -3
pop()
top()    → 0
getMin() → -2
```

**Constraints**
* `-2^31 <= val <= 2^31 - 1`; at most `3 * 10^4` calls.
""",
    test=r"""
TEST(example) {
    MinStack s;
    s.push(-2);
    s.push(0);
    s.push(-3);
    expectEqual(-3, s.getMin());
    s.pop();
    expectEqual(0, s.top());
    expectEqual(-2, s.getMin());
}

TEST(duplicatesOfMinimum) {
    MinStack s;
    s.push(1);
    s.push(1);
    s.pop();
    expectEqual(1, s.getMin());
}
""",
    versions=[
        dict(
            name='Search the minimum',
            idea='An ordinary stack; getMin looks at all values.',
            approach=r"""
**Nothing extra is stored.** `push`, `pop` and `top` are ordinary list operations. Only `getMin` is slow, because it goes through the whole stack.

* Time: **O(n)** — for `getMin`; all other methods take O(1).
* Space: **O(n)** — the values.
""",
            code=r"""
class MinStack {
    std::vector<int> values;

public:
    void push(int val) { values.push_back(val); }

    void pop() { values.pop_back(); }

    int top() { return values.back(); }

    int getMin() {
        int min = values.front();
        for (int v : values) min = std::min(min, v);
        return min;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(ops) {
  const S = []; A.step('The stack is empty.', A.stack('stack', S)); for (const o of ops) { if (typeof o === 'number') { S.push(o); A.step(`push ${o}.`, A.stack('stack', S)); } else if (o === 'pop') { const x = S.pop(); A.step(`pop removes ${x}.`, A.stack('stack', S)); } else if (o === 'top') A.step(`top returns ${S.at(-1)}.`, A.stack('stack', S)); else { const m = Math.min(...S); A.step(`getMin compares ${S.length} value${S.length > 1 ? 's' : ''}: ${m}.`, A.arr('values', S, { hl: { [S.indexOf(m)]: 'ok' } }), A.stack('stack', S)); } }
}
A.scenario('Minimum changes back', 'push -2, 0, -3 · getMin · pop · top · getMin', () => run([-2, 0, -3, 'getMin', 'pop', 'top', 'getMin']));
A.scenario('Equal minima', 'push 1, 1 · pop · getMin', () => run([4, 1, 1, 'pop', 'getMin']));
""",
        ),
        dict(
            name='Value-and-minimum pairs',
            idea='Store, with every pushed value, the minimum of the stack at that moment.',
            approach=r"""
**Pairs.** Each stack entry is `(value, minSoFar)` where `minSoFar = min(value, previous top's minSoFar)`. Popping restores the previous
minimum automatically, because it is stored in the entry below.

* Time: **O(1)** — every operation touches only the top.
* Space: **O(n)** — two numbers per element.
""",
            code=r"""
class MinStack {
    struct Entry {
        int value;
        int min;
    };

    std::stack<Entry> stack;

public:
    void push(int val) {
        int min = stack.empty() ? val : std::min(val, stack.top().min);
        stack.push(Entry{val, min});
    }

    void pop() { stack.pop(); }

    int top() { return stack.top().value; }

    int getMin() { return stack.top().min; }
};
""",
            trace=r"""
A.scenario('Example sequence', 'push -2, 0, -3 · getMin · pop · top · getMin', () => {
  const st = [];
  const view = () => A.stack('stack (value | min so far)', st.map(e => `${e[0]} | ${e[1]}`));
  A.step('Each entry stores its value and the minimum of the stack up to that point.', view());
  for (const v of [-2, 0, -3]) { const m = st.length ? Math.min(v, st[st.length - 1][1]) : v; st.push([v, m]); A.step(`push(${v}): the minimum so far is min(${v}, previous minimum) = ${m}.`, view()); }
  A.step(`getMin(): read the top entry's minimum: ${st[st.length - 1][1]}. No searching needed.`, view(), A.text('getMin', st[st.length - 1][1], 'ok'));
  const p = st.pop(); A.step(`pop(): remove ${p[0]}. The entry below still remembers its own minimum.`, view());
  A.step(`top() = ${st[st.length - 1][0]}, getMin() = ${st[st.length - 1][1]}.`, view(), A.text('top / getMin', `${st[st.length - 1][0]} / ${st[st.length - 1][1]}`, 'ok'));
});
""",
        ),
    ],
)
