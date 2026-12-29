"""946. Validate Stack Sequences"""

PROBLEM = dict(
    num=946,
    slug='validate-stack-sequences',
    title='Validate Stack Sequences',
    diff='Medium',
    topic='Stack',
    spec=r"""
Given two arrays `pushed` and `popped` with distinct values, return `true` if they could be the result of a sequence of push and pop
operations on an initially empty stack.

**Example**
```
pushed = [1,2,3,4,5], popped = [4,5,3,2,1] → true
pushed = [1,2,3,4,5], popped = [4,3,5,1,2] → false
```

**Constraints**
* `1 <= n <= 1000`; `popped` is a permutation of `pushed`
""",
    test=r"""
static ValidateStackSequences solution;

TEST(examples) {
    expectTrue(solution.validateStackSequences({1, 2, 3, 4, 5}, {4, 5, 3, 2, 1}));
    expectFalse(solution.validateStackSequences({1, 2, 3, 4, 5}, {4, 3, 5, 1, 2}));
    expectTrue(solution.validateStackSequences({1}, {1}));
    expectTrue(solution.validateStackSequences({2, 1, 0}, {1, 2, 0}));
}
""",
    versions=[
        dict(
            name='Simulate with a stack',
            idea='Replay the pushes on a real stack and pop greedily whenever the top is the next value to pop.',
            approach=r"""
**Greedy replay.** Push values in order. After each push, pop while the top equals the next expected popped value. Popping as early as
possible never hurts, because a value on top can only leave by being popped now or later, and later only buries it. The sequence is valid
iff the stack ends empty.

* Time: **O(n)** — each value is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class ValidateStackSequences {
public:
    bool validateStackSequences(const std::vector<int>& pushed, const std::vector<int>& popped) {
        std::stack<int> stack;
        int j = 0;
        for (int v : pushed) {
            stack.push(v);
            while (!stack.empty() && stack.top() == popped[j]) {
                stack.pop();
                ++j;
            }
        }
        return stack.empty();
    }
};
""",
            trace=r"""
function run(pushed, popped) {
  const st = []; let j = 0;
  A.step('Push in order; pop whenever the top is the next value we must pop.', A.arr('pushed', pushed), A.arr('popped', popped), A.stack('stack', st));
  pushed.forEach((v, i) => {
    st.push(v); const out = [];
    while (st.length && st[st.length - 1] === popped[j]) { out.push(st.pop()); j++; }
    A.step(`Push ${v}.${out.length ? ` The top matches the next pop: pop ${out.join(', ')}.` : ''}`, A.arr('pushed', pushed, { hl: { [i]: 'cur' } }), A.arr('popped', popped, { hl: Object.fromEntries(Array.from({ length: j }, (_, k) => [k, 'ok'])), ptr: j < popped.length ? { [j]: 'next' } : {} }), A.stack('stack', st));
  });
  const ok = st.length === 0;
  A.step(ok ? 'The stack is empty: the sequences are consistent.' : `${st[st.length - 1]} is stuck on top but ${popped[j]} must come out next.`, A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Valid', '[4,5,3,2,1]', () => run([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]));
A.scenario('Invalid', '[4,3,5,1,2]', () => run([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]));
""",
        ),
        dict(
            name='Use the input as the stack',
            idea='The finished part of the pushed array has room for the stack.',
            approach=r"""
**In place.** The stack never contains more numbers than were read, so it fits into the front of `pushed`. `size` is the number of entries. The input is overwritten.

* Time: **O(n)** — each number is written and removed at most once.
* Space: **O(1)** — besides the overwritten input.
""",
            code=r"""
class ValidateStackSequences {
public:
    bool validateStackSequences(std::vector<int> pushed, const std::vector<int>& popped) {
        int size = 0, next = 0;
        for (int x : pushed) {
            pushed[size++] = x;
            while (size > 0 && pushed[size - 1] == popped[next]) {
                --size;
                ++next;
            }
        }
        return size == 0;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(p, q) {
  p = p.slice(); let s = 0, n = 0; A.step('The front of pushed serves as the stack.', A.arr('pushed', p), A.arr('popped', q)); for (let i = 0; i < p.length; i++) { const x = p[i]; p[s++] = x; const V = c => [A.arr('pushed', p, { ...(s ? { range: [0, s - 1] } : {}), hl: { ...(s ? { [s - 1]: c } : {}) } }), A.arr('popped', q, { hl: n < q.length ? { [n]: 'cur' } : {} }), A.vars({ size: s })]; A.step(`Push ${x} to place ${s - 1}.`, V('sel')); while (s && p[s - 1] === q[n]) { s--; n++; A.step(`Pop ${q[n - 1]}: ${s} left on the stack.`, V('sel')); } } A.step(s ? `${s} number${s > 1 ? 's' : ''} cannot be popped in this order.` : 'The stack is empty.', A.text('Result', !s, s ? 'bad' : 'ok'));
}
A.scenario('Valid', '[4,5,3,2,1]', () => run([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]));
A.scenario('Invalid', '[4,3,5,1,2]', () => run([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]));
""",
        ),
    ],
)
