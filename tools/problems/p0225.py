"""225. Implement Stack using Queues"""

PROBLEM = dict(
    num=225,
    slug='implement-stack-using-queues',
    title='Implement Stack using Queues',
    diff='Easy',
    topic='Design',
    spec=r"""
Implement a LIFO stack (`push`, `pop`, `top`, `empty`) using only queue operations (add to back, remove/peek from front, size, isEmpty).

**Example**
```
push(1); push(2); top() → 2; pop() → 2; empty() → false
```

**Constraints**
* At most 100 calls; `pop`/`top` are only called on a non-empty stack.
""",
    test=r"""
TEST(example) {
    MyStack s;
    s.push(1);
    s.push(2);
    expectEqual(2, s.top());
    expectEqual(2, s.pop());
    expectFalse(s.empty());
    s.push(3);
    expectEqual(3, s.pop());
    expectEqual(1, s.pop());
    expectTrue(s.empty());
}
""",
    versions=[
        dict(
            name='Two queues',
            idea='Move all but the last element to a second queue when removing.',
            approach=r"""
**Expensive removal.** `push` simply appends and remembers the top. For `pop`, the last element must become the first: move all others to the helper queue, the last one moved becomes the new top, and both queues change roles.

* Time: **O(n)** — for `pop`; the other methods take O(1).
* Space: **O(n)** — both queues.
""",
            code=r"""
class MyStack {
    std::deque<int> queue;
    std::deque<int> helper;
    int top_ = 0;

public:
    void push(int x) {
        queue.push_back(x);
        top_ = x;
    }

    int pop() {
        while (std::ssize(queue) > 1) {
            top_ = queue.front();
            queue.pop_front();
            helper.push_back(top_);
        }
        int last = queue.front();
        queue.pop_front();
        std::deque<int> t = queue;
        queue = helper;
        helper = t;
        return last;
    }

    int top() { return top_; }

    bool empty() { return queue.empty(); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  let Q = [], H = [], t = '–'; const V = h => [A.arr('queue, front first', Q, { noIdx: true, hl: h }), A.arr('helper', H, { noIdx: true }), A.vars({ top: t })]; A.step('push only appends.', V({})); for (const [o, x] of O) { if (o === 'push') { Q.push(x); t = x; A.step(`push ${x}.`, V({ [Q.length - 1]: 'ok' })); } else if (o === 'pop') { const n = Q.length - 1; while (Q.length > 1) { t = Q.shift(); H.push(t); } if (n) A.step(`pop: move ${n} element${n > 1 ? 's' : ''} to the helper.`, V({ 0: 'cur' })); const l = Q.shift(); [Q, H] = [H, Q]; if (!Q.length) t = '–'; A.step(`pop: return ${l}; both queues change roles.`, V({})); } else A.step(`top: ${t}.`, V({ [Q.length - 1]: 'cur' })); }
}
A.scenario('Push and pop', 'push 1, 2, 3 · pop · top · push 4 · pop · pop', () => run([['push', 1], ['push', 2], ['push', 3], ['pop'], ['top'], ['push', 4], ['pop'], ['pop']]));
""",
        ),
        dict(
            name='One queue with rotation',
            idea='After adding a new element to the queue, rotate the older ones behind it so the newest is always at the front.',
            approach=r"""
**Rotate on push.** Add `x` at the back, then move the `size - 1` older elements from the front to the back. Now `x` is at the front, so
`pop` and `top` are plain queue operations.

* Time: **O(n)** — per push; pop/top are O(1).
* Space: **O(n)** — the queue.
""",
            code=r"""
class MyStack {
    std::queue<int> queue;

public:
    void push(int x) {
        queue.push(x);
        for (int i = 1; i < std::ssize(queue); ++i) {
            const int front = queue.front();
            queue.pop();
            queue.push(front);
        }
    }

    int pop() {
        const int front = queue.front();
        queue.pop();
        return front;
    }

    int top() { return queue.front(); }

    bool empty() { return queue.empty(); }
};
""",
            trace=r"""
A.scenario('Push and pop', 'push 1, 2, 3 · pop · top', () => {
  const q = [];
  const view = msg => A.step(msg, A.arr('queue (front → back)', q, { hl: { 0: 'ok' } }));
  for (const x of [1, 2, 3]) { q.push(x); view(`push(${x}): add it at the back.`); for (let i = 1; i < q.length; i++) q.push(q.shift()); view(`Rotate the ${q.length - 1} older element${q.length > 2 ? 's' : ''} behind it: ${x} is now at the front.`); }
  const v = q.shift(); view(`pop() → ${v}, taken from the front.`);
  view(`top() → ${q[0]}.`);
});
""",
        ),
    ],
)
