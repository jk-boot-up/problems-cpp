"""117. Populating Next Right Pointers in Each Node II"""

PROBLEM = dict(
    num=117,
    slug='populating-next-right-pointers-in-each-node-ii',
    title='Populating Next Right Pointers in Each Node II',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Each node of a binary tree has an extra pointer `next`. Set every `next` to the node immediately to its right on the same level, or
to `null` if there is none. The tree is not necessarily perfect.

**Example**
```
Input:  [1,2,3,4,5,null,7]
Output: levels linked as  1 → null,  2 → 3 → null,  4 → 5 → 7 → null
```

**Constraints**
* `0 <= n <= 6000`; `-100 <= Node.val <= 100`

**Follow-up:** constant extra space (the recursion stack does not count).
""",
    test=r"""
static PopulatingNextRight solution;

static std::vector<std::string> levels(PopulatingNextRight::Node* root) {
    std::vector<std::string> out;
    for (PopulatingNextRight::Node* start = root; start != nullptr;) {
        std::string sb;
        PopulatingNextRight::Node* nextStart = nullptr;
        for (PopulatingNextRight::Node* n = start; n != nullptr; n = n->next) {
            sb += std::to_string(n->val);
            sb += ' ';
            if (nextStart == nullptr) nextStart = n->left != nullptr ? n->left : n->right;
        }
        out.push_back(trim(sb));
        PopulatingNextRight::Node* probe = start;
        while (nextStart == nullptr && probe != nullptr) {
            nextStart = probe->left != nullptr ? probe->left : probe->right;
            probe = probe->next;
        }
        start = nextStart;
    }
    return out;
}

TEST(example) {
    PopulatingNextRight::Node* n4 = new PopulatingNextRight::Node(4);
    PopulatingNextRight::Node* n5 = new PopulatingNextRight::Node(5);
    PopulatingNextRight::Node* n7 = new PopulatingNextRight::Node(7);
    PopulatingNextRight::Node* root = new PopulatingNextRight::Node(1, new PopulatingNextRight::Node(2, n4, n5),
                                                                    new PopulatingNextRight::Node(3, nullptr, n7));
    solution.connect(root);
    expectEqual({"1", "2 3", "4 5 7"}, levels(root));
    expectTrue(n7->next == nullptr);
    for (PopulatingNextRight::Node* n : {n4, n5, n7, root->left, root->right, root}) delete n;
}

TEST(empty) { expectTrue(solution.connect(nullptr) == nullptr); }
""",
    versions=[
        dict(
            name='BFS with a queue',
            idea='Process the tree level by level; link each node to the next one in its level.',
            approach=r"""
**Level-order queue.** For each level, pop its nodes in order and set `prev->next = node`.

* Time: **O(n)** — each node is enqueued once.
* Space: **O(w)** — the queue holds a whole level.
""",
            code=r"""
class PopulatingNextRight {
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
        if (root == nullptr) return nullptr;
        std::queue<Node*> queue;
        queue.push(root);
        while (!queue.empty()) {
            Node* prev = nullptr;
            for (int size = std::ssize(queue); size > 0; --size) {
                Node* n = queue.front();
                queue.pop();
                if (prev != nullptr) prev->next = n;
                prev = n;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr); let q = [root];
  while (q.length) {
    for (let i = 0; i + 1 < q.length; i++) q[i].next = q[i + 1];
    A.step(`Level ${q.map(n => n.val).join(', ')}: link each node to the next one in the queue.`, A.tree('tree', root, { next: true, hl: Object.fromEntries(q.map(n => [n.id, 'ok'])) }), A.arr('queue', q.map(n => n.val)));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean));
  }
}
A.scenario('Gaps in the tree', '[1,2,3,4,5,null,7]', () => run([1, 2, 3, 4, 5, null, 7]));
""",
        ),
        dict(
            name='Level walk with O(1) space',
            idea='Walk each level through the next pointers already set, and link the children into the level below.',
            approach=r"""
**Use the current level as a linked list.** Starting from `levelStart`, walk the level through `next`. For each node, append its
children to a chain for the next level, using a `dummy` head and a `tail` pointer. When the level ends, move to `dummy->next`.

* Time: **O(n)** — each node is visited once.
* Space: **O(1)** — a dummy node and two pointers.
""",
            code=r"""
class PopulatingNextRight {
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
        Node* levelStart = root;
        while (levelStart != nullptr) {
            Node dummy(0);
            Node* tail = &dummy;
            for (Node* n = levelStart; n != nullptr; n = n->next) {
                if (n->left != nullptr) {
                    tail->next = n->left;
                    tail = tail->next;
                }
                if (n->right != nullptr) {
                    tail->next = n->right;
                    tail = tail->next;
                }
            }
            levelStart = dummy.next;
        }
        return root;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr);
  let start = root;
  A.step('Walk each level through its next pointers, linking the children into the level below as we go.', A.tree('tree', root, { next: true }));
  while (start) {
    const dummy = { next: null }; let tail = dummy; const hl = {};
    for (let n = start; n; n = n.next) {
      hl[n.id] = 'cur';
      for (const c of [n.left, n.right]) if (c) { tail.next = c; tail = c; hl[c.id] = 'ok'; }
      A.step(`At ${n.val}: append its children to the next level's chain${tail !== dummy ? `, which now ends at ${tail.val}` : ''}.`, A.tree('tree', root, { next: true, hl }));
      hl[n.id] = 'sel';
    }
    start = dummy.next;
  }
  A.step('Every level is linked left to right. The dashed arrows are the next pointers.', A.tree('tree', root, { next: true }));
}
A.scenario('Gaps in the tree', '[1,2,3,4,5,null,7]', () => run([1, 2, 3, 4, 5, null, 7]));
""",
        ),
    ],
)
