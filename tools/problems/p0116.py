"""116. Populating Next Right Pointers in Each Node"""

PROBLEM = dict(
    num=116,
    slug='populating-next-right-pointers-in-each-node',
    title='Populating Next Right Pointers in Each Node',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
In a **perfect** binary tree (all leaves on the same level, every parent has two children), set each `next` pointer to the node on its right,
or `null` at the end of a level. Use O(1) extra space.

**Example**
```
[1,2,3,4,5,6,7] → levels linked: 1 → null; 2 → 3 → null; 4 → 5 → 6 → 7 → null
```

**Constraints**
* `0 <= n <= 2^12 - 1`
""",
    test=r"""
static PopulatingNextRightPerfect solution;

TEST(perfectTree) {
    std::vector<PopulatingNextRightPerfect::Node*> n(8);
    for (int i = 7; i >= 1; --i)
        n[i] = new PopulatingNextRightPerfect::Node(i, 2 * i < 8 ? n[2 * i] : nullptr,
                                                    2 * i + 1 < 8 ? n[2 * i + 1] : nullptr);
    solution.connect(n[1]);
    expectTrue(n[1]->next == nullptr);
    expectTrue(n[3] == n[2]->next);
    expectTrue(n[5] == n[4]->next);
    expectTrue(n[6] == n[5]->next);
    expectTrue(n[7] == n[6]->next);
    expectTrue(n[7]->next == nullptr);
    for (PopulatingNextRightPerfect::Node* node : n) delete node;
}
""",
    versions=[
        dict(
            name='Queue by levels',
            idea='Link each node to its successor in the queue as long as the level continues.',
            approach=r"""
**Breadth-first search.** The size of the queue at the beginning of a level tells how many nodes belong to it. The last node of the level keeps `nullptr`. This works for every tree, not only for perfect ones.

* Time: **O(n)** — each node enters the queue once.
* Space: **O(n)** — the last level holds half of the nodes.
""",
            code=r"""
class PopulatingNextRightPerfect {
public:
    struct Node {
        int val = 0;
        Node* left = nullptr;
        Node* right = nullptr;
        Node* next = nullptr;

        Node(int val, Node* left, Node* right) : val(val), left(left), right(right) {}
    };

    Node* connect(Node* root) {
        if (root == nullptr) return nullptr;
        std::queue<Node*> queue;
        queue.push(root);
        while (!queue.empty()) {
            for (int left = std::ssize(queue); left > 0; --left) {
                Node* node = queue.front();
                queue.pop();
                if (left > 1) node->next = queue.front();
                if (node->left != nullptr) queue.push(node->left);
                if (node->right != nullptr) queue.push(node->right);
            }
        }
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = {}; let Q = [R], d = 0; const W = h => [A.tree('tree', R, { hl: h }), A.arr('queue', Q.map(x => x.val), { noIdx: true }), A.map('next', L)]; A.step('The root is alone on its level.', W({})); while (Q.length) { let n = Q.length; d++; for (; n > 0; n--) { const x = Q.shift(); L[x.val] = n > 1 ? Q[0].val : 'null'; const h = { [x.id]: 'cur', ...(n > 1 ? { [Q[0].id]: 'ok' } : {}) }; if (x.left) Q.push(x.left); if (x.right) Q.push(x.right); A.step(n > 1 ? `${x.val} points to ${L[x.val]}.` : `${x.val} is the last one on level ${d}: null.`, W(h)); } } A.step('All levels are linked.', A.map('Result', L));
}
A.scenario('Perfect tree', '[1,2,3,4,5,6,7]', () => run([1, 2, 3, 4, 5, 6, 7]));
""",
        ),
        dict(
            name='Use the level above',
            idea="In a perfect tree, link left → right child, and right child → the next node's left child, level by level.",
            approach=r"""
**Leftmost walk.** For each level starting at `leftmost`, walk it via `next`: set `node->left->next = node->right` and, if `node->next` exists,
`node->right->next = node->next->left`. Move to `leftmost->left`.

* Time: **O(n)** — each node once.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class PopulatingNextRightPerfect {
public:
    /** Tree node with a next pointer. */
    struct Node {
        int val = 0;
        Node* left = nullptr;
        Node* right = nullptr;
        Node* next = nullptr;

        explicit Node(int val) : val(val) {}

        Node(int val, Node* left, Node* right) : val(val), left(left), right(right) {}
    };

    Node* connect(Node* root) {
        for (Node* leftmost = root; leftmost != nullptr && leftmost->left != nullptr; leftmost = leftmost->left) {
            for (Node* n = leftmost; n != nullptr; n = n->next) {
                n->left->next = n->right;
                if (n->next != nullptr) n->right->next = n->next->left;
            }
        }
        return root;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr);
  A.step('Use the next pointers of each level to wire up the level below it.', A.tree('tree', root, { next: true }));
  for (let lm = root; lm && lm.left; lm = lm.left) {
    for (let n = lm; n; n = n.next) { n.left.next = n.right; if (n.next) n.right.next = n.next.left; A.step(`At ${n.val}: link ${n.left.val} → ${n.right.val}${n.next ? ` and ${n.right.val} → ${n.next.left.val} (the next node's left child)` : ''}.`, A.tree('tree', root, { next: true, hl: { [n.id]: 'cur', [n.left.id]: 'ok', [n.right.id]: 'ok' } })); }
  }
  A.step('Every level is linked.', A.tree('tree', root, { next: true }));
}
A.scenario('Perfect tree', '[1,2,3,4,5,6,7]', () => run([1, 2, 3, 4, 5, 6, 7]));
""",
        ),
    ],
)
