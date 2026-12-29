"""232. Implement Queue using Stacks"""

PROBLEM = dict(
    num=232,
    slug='implement-queue-using-stacks',
    title='Implement Queue using Stacks',
    diff='Easy',
    topic='Design',
    spec=r"""
Implement a FIFO queue (`push`, `pop`, `peek`, `empty`) using only two stacks (push to top, pop/peek from top, size, isEmpty).

**Example**
```
push(1); push(2); peek() → 1; pop() → 1; empty() → false
```

**Constraints**
* At most 100 calls; `pop`/`peek` are only called on a non-empty queue.

**Follow-up:** amortized O(1) per operation.
""",
    test=r"""
TEST(example) {
    MyQueue q;
    q.push(1);
    q.push(2);
    expectEqual(1, q.peek());
    expectEqual(1, q.pop());
    expectFalse(q.empty());
    q.push(3);
    expectEqual(2, q.pop());
    expectEqual(3, q.pop());
    expectTrue(q.empty());
}
""",
    versions=[
        dict(
            name='Move at each push',
            idea='Keep the front on top by moving everything twice for a new element.',
            approach=r"""
**Expensive insertion.** To put the new element at the bottom, move all others to a second stack, push the new one, and move them back. Reading and removing are simple, but `push` always handles the whole queue.

* Time: **O(n)** — for `push`; the other methods take O(1).
* Space: **O(n)** — both stacks.
""",
            code=r"""
class MyQueue {
    std::stack<int> stack;
    std::stack<int> helper;

public:
    void push(int x) {
        while (!stack.empty()) {
            helper.push(stack.top());
            stack.pop();
        }
        stack.push(x);
        while (!helper.empty()) {
            stack.push(helper.top());
            helper.pop();
        }
    }

    int pop() {
        const int top = stack.top();
        stack.pop();
        return top;
    }

    int peek() { return stack.top(); }

    bool empty() { return stack.empty(); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const S = [], H = [], V = () => [A.stack('stack', S.slice()), A.stack('helper', H.slice())]; A.step('The front of the queue is always on top.', V()); for (const [o, x] of O) { if (o === 'push') { const n = S.length; while (S.length) H.push(S.pop()); if (n) A.step(`push ${x}: move ${n} element${n > 1 ? 's' : ''} to the helper.`, V()); S.push(x); A.step(`push ${x}: put it at the bottom.`, V()); while (H.length) S.push(H.pop()); if (n) A.step('Move the others back.', V()); } else if (o === 'pop') { const y = S.pop(); A.step(`pop: ${y}.`, V()); } else A.step(`peek: ${S.at(-1)}.`, V()); }
}
A.scenario('Push and pop', 'push 1, 2, 3 · peek · pop · push 4 · pop', () => run([['push', 1], ['push', 2], ['push', 3], ['peek'], ['pop'], ['push', 4], ['pop']]));
""",
        ),
        dict(
            name='Two stacks, lazy transfer',
            idea='Push onto an inbox stack; pop from an outbox stack, refilling it (which reverses the order) only when it is empty.',
            approach=r"""
**Inbox / outbox.** `push` goes onto `in`. `pop`/`peek` read from `out`; if `out` is empty, move everything from `in` to `out`, which reverses
it so the oldest element is on top. Each element moves at most once.

* Time: **O(1)** — amortized per operation.
* Space: **O(n)** — the two stacks.
""",
            code=r"""
class MyQueue {
    std::stack<int> in;
    std::stack<int> out;

public:
    void push(int x) { in.push(x); }

    int pop() {
        peek();
        const int top = out.top();
        out.pop();
        return top;
    }

    int peek() {
        if (out.empty()) {
            while (!in.empty()) {
                out.push(in.top());
                in.pop();
            }
        }
        return out.top();
    }

    bool empty() { return in.empty() && out.empty(); }
};
""",
            trace=r"""
A.scenario('Push and pop', 'push 1, 2, 3 · pop · push 4 · pop, pop, pop', () => {
  const inS = [], outS = [];
  const view = msg => A.step(msg, A.stack('in (push here)', inS), A.stack('out (pop here)', outS));
  const pop = () => { if (!outS.length) { while (inS.length) outS.push(inS.pop()); view('out is empty: move everything from in to out. That reverses the order, so the oldest is on top.'); } const v = outS.pop(); view(`pop() → ${v}.`); };
  for (const x of [1, 2, 3]) { inS.push(x); view(`push(${x}) onto in.`); }
  pop(); inS.push(4); view('push(4) onto in. out still has older items, so no transfer is needed.');
  pop(); pop(); pop();
});
""",
        ),
    ],
)
