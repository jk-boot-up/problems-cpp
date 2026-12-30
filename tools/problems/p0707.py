"""707. Design Linked List"""

PROBLEM = dict(
    num=707,
    slug='design-linked-list',
    title='Design Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Implement a list without library classes: `get(index)` (or -1), `addAtHead`, `addAtTail`, `addAtIndex(index, val)` (insert before this index; at the end if `index` equals the length; ignore larger ones), `deleteAtIndex(index)`.

**Example**
```
addAtHead(1), addAtTail(3), addAtIndex(1, 2) → 1, 2, 3
get(1) → 2, deleteAtIndex(1), get(1) → 3
```

**Constraints**
* up to `2000` calls
""",
    test=r"""
TEST(examples) {
    MyLinkedList l;
    l.addAtHead(1);
    l.addAtTail(3);
    l.addAtIndex(1, 2);
    expectEqual(2, l.get(1));
    l.deleteAtIndex(1);
    expectEqual(3, l.get(1));
    expectEqual(-1, l.get(2));
    l.addAtIndex(5, 9);
    expectEqual(-1, l.get(5));
    l.addAtIndex(2, 7);
    expectEqual(7, l.get(2));
    l.deleteAtIndex(0);
    expectEqual(3, l.get(0));
    l.deleteAtIndex(3);
    expectEqual(7, l.get(1));
}
""",
    versions=[
        dict(
            name='Singly linked',
            idea='One pointer per node and one sentinel in front of the head.',
            approach=r"""
**Find the node before.** Inserting and deleting change the pointer of the previous node; the sentinel makes sure that there always is one. Appending needs a walk through the whole list.

* Time: **O(n)** — per access, also at the tail; O(1) at the head.
* Space: **O(n)** — the nodes, with one pointer each.
""",
            code=r"""
class MyLinkedList {
    struct Node {
        int val = 0;
        std::unique_ptr<Node> next;  // every node owns the next one
    };

    Node start;  // sentinel before the first element
    int size = 0;

public:
    int get(int index) { return index < 0 || index >= size ? -1 : before(index)->next->val; }

    void addAtHead(int val) { addAtIndex(0, val); }

    void addAtTail(int val) { addAtIndex(size, val); }

    void addAtIndex(int index, int val) {
        if (index > size) return;
        Node* b = before(index);
        auto node = std::make_unique<Node>();
        node->val = val;
        node->next = std::move(b->next);
        b->next = std::move(node);
        ++size;
    }

    void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node* b = before(index);
        b->next = std::move(b->next->next);  // frees the node in between
        --size;
    }

private:
    Node* before(int index) {
        Node* n = &start;
        while (index-- > 0) n = n->next.get();
        return n;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const l = []; const V = h => A.list('list with one sentinel', ['start', ...l], { hl: h }); A.step('Only the sentinel.', V({})); for (const [o, i, v] of O) { const n = l.length; if (o === 'get') { const b = i >= n; A.step(b ? `get(${i}): there is no such index.` : `get(${i}): walk ${i + 1} step${i ? 's' : ''}.`, V(Object.fromEntries([...Array(b ? 0 : i + 2).keys()].map(k => [k, k === i + 1 ? 'ok' : 'sel']))), A.text('Result', b ? -1 : l[i], b ? 'bad' : 'ok')); continue; } const k = o === 'head' ? 0 : o === 'tail' ? n : i; A.step(`${o === 'delete' ? 'Delete' : `Insert ${v}`} at ${k}: walk to the node before it.`, V(Object.fromEntries([...Array(k + 1).keys()].map(j => [j, j === k ? 'cur' : 'sel'])))); if (o === 'delete') l.splice(k, 1); else l.splice(k, 0, v); A.step(o === 'delete' ? 'It now points to the node after next.' : 'It now points to the new node.', V(o === 'delete' ? { [k]: 'cur' } : { [k + 1]: 'ok' })); }
}
A.scenario('Insert, read, delete', '6 calls', () => run([['head', 0, 1], ['tail', 0, 3], ['add', 1, 2], ['get', 1], ['delete', 1], ['get', 1]]));
""",
        ),
        dict(
            name='Doubly linked with sentinels',
            idea='Two dummy nodes at the ends remove all special cases; walk from the closer end.',
            approach=r"""
**Every node has two neighbours.** With sentinels before the head and behind the tail, inserting and removing always look the same. A helper finds the node at an index from the nearer end; index `size` is the sentinel at the end, so inserting before it appends.

* Time: **O(n)** — per access by index, at most `n / 2` steps; O(1) at both ends.
* Space: **O(n)** — the nodes.
""",
            code=r"""
class MyLinkedList {
    struct Node {
        int val = 0;
        Node* prev = nullptr;
        std::unique_ptr<Node> next;  // every node owns the next one
    };

    Node first;  // sentinels before the first and after the last element
    Node* last;
    int size = 0;

public:
    MyLinkedList() {
        first.next = std::make_unique<Node>();
        last = first.next.get();
        last->prev = &first;
    }

    // The nodes point back to the sentinel inside this object, so it must stay where it is.
    MyLinkedList(const MyLinkedList&) = delete;
    MyLinkedList& operator=(const MyLinkedList&) = delete;

    int get(int index) { return index < 0 || index >= size ? -1 : node(index)->val; }

    void addAtHead(int val) { addAtIndex(0, val); }

    void addAtTail(int val) { addAtIndex(size, val); }

    void addAtIndex(int index, int val) {
        if (index > size) return;
        Node* after = node(index);
        Node* before = after->prev;
        auto n = std::make_unique<Node>();
        n->val = val;
        n->prev = before;
        after->prev = n.get();
        n->next = std::move(before->next);
        before->next = std::move(n);
        ++size;
    }

    void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node* n = node(index);
        n->next->prev = n->prev;
        n->prev->next = std::move(n->next);  // frees n
        --size;
    }

private:
    Node* node(int index) {
        Node* n;
        if (index < size / 2) {
            n = first.next.get();
            while (index-- > 0) n = n->next.get();
        } else {
            n = last;
            while (index++ < size) n = n->prev;
        }
        return n;
    }
};
""",
            trace=r"""
function run(O) {
  const l = []; const V = h => A.list('list with sentinels', ['first', ...l, 'last'], { hl: h }); A.step('Only the two sentinels.', V({})); for (const [o, i, v] of O) { const n = l.length; if (o === 'get') { const b = i >= n; A.step(b ? `get(${i}): there is no such index.` : `get(${i}): walk from the ${i < n >> 1 ? 'front' : 'back'}.`, V(b ? {} : { [i + 1]: 'ok' }), A.text('Result', b ? -1 : l[i], b ? 'bad' : 'ok')); } else if (o === 'delete') { if (i >= n) { A.step(`deleteAtIndex(${i}): nothing happens.`, V({})); continue; } A.step(`deleteAtIndex(${i}): connect both neighbours of ${l[i]}.`, V({ [i + 1]: 'bad', [i]: 'alt', [i + 2]: 'alt' })); l.splice(i, 1); A.step('The node is gone.', V({})); } else { const k = o === 'head' ? 0 : o === 'tail' ? n : i; if (k > n) { A.step(`addAtIndex(${k}, ${v}): the index is too large.`, V({})); continue; } l.splice(k, 0, v); A.step(`${o === 'head' ? `addAtHead(${v})` : o === 'tail' ? `addAtTail(${v})` : `addAtIndex(${k}, ${v})`}: insert before ${k === n ? 'the last sentinel' : l[k + 1]}.`, V({ [k + 1]: 'ok' })); } }
}
A.scenario('Insert, read, delete', '7 calls', () => run([['head', 0, 1], ['tail', 0, 3], ['add', 1, 2], ['get', 1], ['delete', 1], ['get', 1], ['get', 2]]));
A.scenario('Index at and behind the end', '5 calls', () => run([['add', 0, 5], ['add', 1, 8], ['add', 4, 9], ['delete', 0], ['get', 0]]));
""",
        ),
    ],
)
