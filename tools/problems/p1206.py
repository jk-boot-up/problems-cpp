"""1206. Design Skiplist"""

PROBLEM = dict(
    num=1206,
    slug='design-skiplist',
    title='Design Skiplist',
    diff='Hard',
    topic='Design',
    spec=r"""
Design a skip list without built-in libraries: `search(target)`, `add(num)` (duplicates allowed) and `erase(num)` (removes one copy, false if there is none), each in O(log n) on average.

**Example**
```
add(1), add(2), add(3), search(0) → false
add(4), search(1) → true
erase(0) → false, erase(1) → true, search(1) → false
```

**Constraints**
* up to `5 * 10^4` calls, values up to `2 * 10^4`
""",
    test=r"""
TEST(examples) {
    Skiplist s;
    s.add(1);
    s.add(2);
    s.add(3);
    expectFalse(s.search(0));
    s.add(4);
    expectTrue(s.search(1));
    expectFalse(s.erase(0));
    expectTrue(s.erase(1));
    expectFalse(s.search(1));
    s.add(3);
    expectTrue(s.erase(3));
    expectTrue(s.search(3));
    expectTrue(s.erase(3));
    expectFalse(s.search(3));
    Random r(5);
    std::vector<int> count(50);
    for (int i = 0; i < 2000; ++i) {
        int x = r.nextInt(50);
        if (r.nextBoolean()) {
            s.add(x);
            ++count[x];
        } else if (s.erase(x)) --count[x];
    }
    for (int x = 5; x < 50; ++x) {
        expectEqual(count[x] > 0, s.search(x));
    }
}
""",
    versions=[
        dict(
            name='Sorted linked list',
            idea='One sorted list, always searched from the start.',
            approach=r"""
**Only the bottom level.** Without the upper levels, every call walks past all smaller values.

* Time: **O(n)** — per call.
* Space: **O(n)** — one link per node.
""",
            code=r"""
class Skiplist {
    struct Node {
        int val = -1;
        std::unique_ptr<Node> next;  // every node owns the next one
    };

    Node head;

public:
    Skiplist() = default;

    /** Frees the nodes one by one; the default would recurse once per node, too deep for a long list. */
    ~Skiplist() {
        while (head.next != nullptr) head.next = std::move(head.next->next);
    }

    bool search(int target) {
        Node* p = before(target);
        return p->next != nullptr && p->next->val == target;
    }

    void add(int num) {
        Node* p = before(num);
        auto node = std::make_unique<Node>();
        node->val = num;
        node->next = std::move(p->next);
        p->next = std::move(node);
    }

    bool erase(int num) {
        Node* p = before(num);
        if (p->next == nullptr || p->next->val != num) return false;
        p->next = std::move(p->next->next);  // frees the node in between
        return true;
    }

private:
    /** The last node with a value smaller than num. */
    Node* before(int num) {
        Node* at = &head;
        while (at->next != nullptr && at->next->val < num) at = at->next.get();
        return at;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(ops) {
  const L = []; A.step('A sorted linked list.', A.list('list', L)); for (const [op, x] of ops) { let i = L.findIndex(v => v >= x); if (i < 0) i = L.length; const hit = L[i] === x; if (op === 'add') { L.splice(i, 0, x); A.step(`add(${x}): walk past ${i} node${i === 1 ? '' : 's'} and insert.`, A.list('list', L, { hl: { [i]: 'ok' } })); } else { A.step(`${op}(${x}): walk past ${i} node${i === 1 ? '' : 's'}: ${hit ? 'found' : 'not there'}.`, A.list('list', L, { hl: { ...Object.fromEntries([...Array(i).keys()].map(k => [k, 'sel'])), ...(hit ? { [i]: 'ok' } : {}) } })); if (op === 'erase' && hit) { L.splice(i, 1); A.step(`Unlink ${x}.`, A.list('list', L)); } } }
}
A.scenario('Add, search and erase', 'seven calls', () => run([['add', 1], ['add', 3], ['add', 2], ['search', 0], ['add', 4], ['search', 3], ['erase', 1]]));
""",
        ),
        dict(
            name='Skip list',
            idea='Stack sorted linked lists with fewer and fewer nodes, and move down a level whenever the next node is too large.',
            approach=r"""
**Express lanes.** Every node gets a random height: 1, and one more with probability 1/2 each. Level 0 links all nodes, higher levels fewer. A search starts at the top and goes right while the next value is smaller, then down. The last node visited per level is where links must change for
adding and erasing.

* Time: **O(log n)** — on average, per call.
* Space: **O(n)** — two links per node on average.
""",
            code=r"""
class Skiplist {
    static constexpr int LEVELS = 16;

    struct Node {
        int val;
        std::vector<Node*> next;

        Node(int val, int height) : val(val), next(height) {}
    };

    Node head{-1, LEVELS};
    std::mt19937 random{std::random_device{}()};

public:
    Skiplist() = default;

    // Level 0 links every node, so walking it reaches all of them.
    ~Skiplist() {
        for (Node* n = head.next[0]; n != nullptr;) {
            Node* next = n->next[0];
            delete n;
            n = next;
        }
    }

    Skiplist(const Skiplist&) = delete;
    Skiplist& operator=(const Skiplist&) = delete;

    bool search(int target) {
        Node* n = before(target)[0]->next[0];
        return n != nullptr && n->val == target;
    }

    void add(int num) {
        std::vector<Node*> path = before(num);
        int height = 1;
        while (height < LEVELS && std::bernoulli_distribution(0.5)(random)) ++height;
        Node* n = new Node(num, height);
        for (int l = 0; l < height; ++l) {
            n->next[l] = path[l]->next[l];
            path[l]->next[l] = n;
        }
    }

    bool erase(int num) {
        std::vector<Node*> path = before(num);
        Node* n = path[0]->next[0];
        if (n == nullptr || n->val != num) return false;
        for (int l = 0; l < std::ssize(n->next); ++l) path[l]->next[l] = n->next[l];
        delete n;
        return true;
    }

private:
    /** On every level, the last node with a value smaller than num. */
    std::vector<Node*> before(int num) {
        std::vector<Node*> path(LEVELS);
        Node* at = &head;
        for (int l = LEVELS - 1; l >= 0; --l) {
            while (at->next[l] != nullptr && at->next[l]->val < num) at = at->next[l];
            path[l] = at;
        }
        return path;
    }
};
""",
            trace=r"""
function run(H, ops) {
  let N = Object.entries(H).map(([v, h]) => ({ v: +v, h })).sort((a, b) => a.v - b.v); const top = 3; const V = hl => A.grid('levels (top to bottom)', [3, 2, 1].map(l => ['start', ...N.map(n => (n.h >= l ? n.v : '·'))]), { hl }); A.step('Every node is on the bottom level; some are also on higher ones.', V({}));
  const find = x => { let at = -1; const hl = {}, path = []; for (let l = top; l >= 1; l--) { hl[`${top - l},${at + 1}`] = 'sel'; for (let j = at + 1; j < N.length; j++) { if (N[j].h < l) continue; if (N[j].v < x) { at = j; hl[`${top - l},${j + 1}`] = 'sel'; } else { hl[`${top - l},${j + 1}`] = 'alt'; break; } } path.push(at < 0 ? 'start' : N[at].v); } return { at, hl, path }; };
  for (const [op, x, h] of ops) { const { at, hl, path } = find(x), hit = N[at + 1]?.v === x; A.step(`${op}(${x}): go right while the next value is smaller, else down. Turning points: ${path.join(', ')}.`, V(hl)); if (op === 'search') A.step(`The next node on the bottom level is ${N[at + 1]?.v ?? 'the end'}: ${hit ? 'found' : 'not found'}.`, V({ [`2,${at + 2}`]: hit ? 'ok' : 'bad' })); else if (op === 'add') { N.splice(at + 1, 0, { v: x, h }); A.step(`Coin tosses give ${x} height ${h}: link it into ${h} level${h > 1 ? 's' : ''}.`, V(Object.fromEntries([...Array(h).keys()].map(k => [`${2 - k},${at + 2}`, 'ok'])))); } else { if (hit) N.splice(at + 1, 1); A.step(hit ? `Unlink ${x} from all its levels.` : `${x} is not there.`, V({})); } }
}
A.scenario('Search and add', '30 to 90', () => run({ 30: 3, 40: 1, 50: 2, 60: 1, 70: 3, 90: 2 }, [['search', 60], ['add', 80, 2], ['add', 45, 1]]));
A.scenario('Erase', '30 to 90', () => run({ 30: 2, 40: 1, 50: 3, 60: 1, 70: 2, 90: 1 }, [['erase', 50], ['search', 50], ['erase', 55]]));
""",
        ),
    ],
)
