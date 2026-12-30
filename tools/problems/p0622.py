"""622. Design Circular Queue"""

PROBLEM = dict(
    num=622,
    slug='design-circular-queue',
    title='Design Circular Queue',
    diff='Medium',
    topic='Design',
    spec=r"""
Implement a fixed-capacity circular queue:

* `MyCircularQueue(int k)`
* `bool enQueue(int value)`, `bool deQueue()` — return `false` when full / empty.
* `int Front()`, `int Rear()` — return `-1` when empty.
* `bool isEmpty()`, `bool isFull()`

**Example**
```
k = 3: enQueue(1) true, enQueue(2) true, enQueue(3) true, enQueue(4) false,
Rear() 3, isFull() true, deQueue() true, enQueue(4) true, Rear() 4
```

**Constraints**
* `1 <= k <= 1000`, up to 3000 calls
""",
    test=r"""
TEST(example) {
    MyCircularQueue q(3);
    expectTrue(q.enQueue(1));
    expectTrue(q.enQueue(2));
    expectTrue(q.enQueue(3));
    expectFalse(q.enQueue(4));
    expectEqual(3, q.Rear());
    expectTrue(q.isFull());
    expectTrue(q.deQueue());
    expectTrue(q.enQueue(4));
    expectEqual(4, q.Rear());
    expectEqual(2, q.Front());
}

TEST(emptyQueue) {
    MyCircularQueue q(1);
    expectTrue(q.isEmpty());
    expectEqual(-1, q.Front());
    expectEqual(-1, q.Rear());
    expectFalse(q.deQueue());
    expectTrue(q.enQueue(9));
    expectTrue(q.isFull());
    expectTrue(q.deQueue());
    expectTrue(q.isEmpty());
}
""",
    versions=[
        dict(
            name='Linked nodes',
            idea='Append at the tail, remove at the head, and count the nodes.',
            approach=r"""
**No fixed array.** Each value gets its own node. The queue is full when the counter reaches `k`. This needs memory only for existing values, but one object for each of them.

* Time: **O(1)** — for every method.
* Space: **O(k)** — one node per value.
""",
            code=r"""
class MyCircularQueue {
    struct Node {
        int value;
        std::unique_ptr<Node> next;

        explicit Node(int value) : value(value) {}
    };

    int capacity;
    std::unique_ptr<Node> head;  // every node owns the next one
    Node* tail = nullptr;
    int size = 0;

public:
    explicit MyCircularQueue(int k) : capacity(k) {}

    bool enQueue(int value) {
        if (isFull()) return false;
        auto node = std::make_unique<Node>(value);
        Node* last = node.get();
        if (size++ == 0) head = std::move(node);
        else tail->next = std::move(node);
        tail = last;
        return true;
    }

    bool deQueue() {
        if (isEmpty()) return false;
        head = std::move(head->next);  // frees the old head
        --size;
        return true;
    }

    int Front() const { return isEmpty() ? -1 : head->value; }

    int Rear() const { return isEmpty() ? -1 : tail->value; }

    bool isEmpty() const { return size == 0; }

    bool isFull() const { return size == capacity; }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(k, O) {
  const L = []; const V = h => [A.list('head → tail', L, { hl: h }), A.vars({ size: L.length, capacity: k })]; A.step(`At most ${k} nodes.`, V({})); for (const [o, x] of O) { if (o === 'enQueue') { const f = L.length === k; if (!f) L.push(x); A.step(f ? `enQueue ${x}: full, return false.` : `enQueue ${x}: append a node.`, V(f ? {} : { [L.length - 1]: 'ok' })); } else if (o === 'deQueue') { const y = L.shift(); A.step(y === undefined ? 'deQueue: empty, return false.' : `deQueue: the head ${y} leaves.`, V({ 0: 'cur' })); } else { const i = o === 'Front' ? 0 : L.length - 1; A.step(`${o}: ${L.length ? L[i] : -1}.`, V({ [i]: 'cur' })); } }
}
A.scenario('Full once', 'k = 3', () => run(3, [['enQueue', 1], ['enQueue', 2], ['enQueue', 3], ['enQueue', 4], ['Rear'], ['deQueue'], ['enQueue', 4], ['Rear'], ['Front']]));
A.scenario('Empty queue', 'k = 1', () => run(1, [['Front'], ['deQueue'], ['enQueue', 7], ['Front'], ['deQueue']]));
""",
        ),
        dict(
            name='Array with head and size',
            idea='A fixed array with a head index and a size; the tail position is (head + size) mod capacity.',
            approach=r"""
**Ring buffer.** Store `head` (index of the front) and `size`. The next free slot is `(head + size) % k` and the rear is
`(head + size - 1) % k`. Dequeue just moves `head` forward. Tracking `size` separates "full" from "empty", which both have head == tail.

* Time: **O(1)** — every operation.
* Space: **O(k)** — the array.
""",
            code=r"""
class MyCircularQueue {
    std::vector<int> data;
    int head = 0;
    int size = 0;

public:
    explicit MyCircularQueue(int k) { data = std::vector<int>(k); }

    bool enQueue(int value) {
        if (isFull()) return false;
        data[(head + size) % std::ssize(data)] = value;
        ++size;
        return true;
    }

    bool deQueue() {
        if (isEmpty()) return false;
        head = (head + 1) % std::ssize(data);
        --size;
        return true;
    }

    int Front() { return isEmpty() ? -1 : data[head]; }

    int Rear() { return isEmpty() ? -1 : data[(head + size - 1) % std::ssize(data)]; }

    bool isEmpty() { return size == 0; }

    bool isFull() { return size == std::ssize(data); }
};
""",
            trace=r"""
function run(k, ops) {
  const d = new Array(k).fill('·'); let head = 0, size = 0;
  const view = () => { const ptr = {}; ptr[head] = 'head'; const t = (head + size) % k; ptr[t] = ptr[t] ? 'head/next' : 'next'; const hl = {}; for (let i = 0; i < size; i++) hl[(head + i) % k] = 'ok'; return A.arr('ring', d, { hl, ptr }); };
  A.step(`A ring of ${k} slots. 'next' is (head + size) mod ${k}.`, view(), A.vars({ head, size }));
  ops.forEach(([op, v]) => {
    let r;
    if (op === 'enQueue') { if (size === k) r = false; else { d[(head + size) % k] = v; size++; r = true; } }
    else if (op === 'deQueue') { if (!size) r = false; else { d[head] = '·'; head = (head + 1) % k; size--; r = true; } }
    else if (op === 'Rear') r = size ? d[(head + size - 1) % k] : -1;
    else r = size === k;
    A.step(`${op}(${v ?? ''}) → ${r}.${op === 'enQueue' && r ? ` Wrote ${v}.` : ''}${op === 'enQueue' && !r ? ' The ring is full.' : ''}${op === 'deQueue' && r ? ' head moves forward.' : ''}`, view(), A.vars({ head, size }));
  });
}
A.scenario('Wrap around', 'k = 3', () => run(3, [['enQueue', 1], ['enQueue', 2], ['enQueue', 3], ['enQueue', 4], ['Rear'], ['deQueue'], ['enQueue', 4], ['Rear']]));
""",
        ),
    ],
)
