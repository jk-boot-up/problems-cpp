"""2196. Create Binary Tree From Descriptions"""

PROBLEM = dict(
    num=2196,
    slug='create-binary-tree-from-descriptions',
    title='Create Binary Tree From Descriptions',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Each `descriptions[i] = [parent, child, isLeft]` says that `child` is the left (1) or right (0) child of `parent`. All values are unique. Build the binary tree and return its root.

**Example**
```
[[20,15,1],[20,17,0],[50,20,1],[50,80,0],[80,19,1]] → [50,20,80,15,17,19]
[[1,2,1],[2,3,0],[3,4,1]]                           → [1,2,null,null,3,4]
```

**Constraints**
* up to `10^4` descriptions
""",
    test=r"""
static TreeFromDescriptions solution;

TEST(examples) {
    expectEqual(
        TreeNode::toList(TreeNode::of({50, 20, 80, 15, 17, 19})),
        TreeNode::toList(solution.createBinaryTree({{20, 15, 1}, {20, 17, 0}, {50, 20, 1}, {50, 80, 0}, {80, 19, 1}})));
    expectEqual(TreeNode::toList(TreeNode::of({1, 2, null, null, 3, 4})),
                TreeNode::toList(solution.createBinaryTree({{1, 2, 1}, {2, 3, 0}, {3, 4, 1}})));
}
""",
    versions=[
        dict(
            name='Find the root, then search the children',
            idea='Look for the root first, then find the children of each node by scanning the list.',
            approach=r"""
**Top down.** The root is the parent that is no child. Building a node searches all descriptions for its children and builds them recursively. Without a map, every node costs a scan.

* Time: **O(n²)** — one scan per node.
* Space: **O(n)** — recursion depth for a chain.
""",
            code=r"""
class TreeFromDescriptions {
public:
    TreeNode* createBinaryTree(const std::vector<std::vector<int>>& descriptions) {
        int root = descriptions[0][0];
        for (bool moved = true; moved;) {
            // go up to the root
            moved = false;
            for (const std::vector<int>& d : descriptions) {
                if (d[1] == root) {
                    root = d[0];
                    moved = true;
                }
            }
        }
        return build(descriptions, root);
    }

private:
    TreeNode* build(const std::vector<std::vector<int>>& descriptions, int value) {
        TreeNode* node = new TreeNode(value);
        for (const std::vector<int>& d : descriptions) {
            if (d[0] != value) continue;
            if (d[2] == 1) node->left = build(descriptions, d[1]);
            else node->right = build(descriptions, d[1]);
        }
        return node;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(D) {
  const L = D.map(d => d.join(',')); let r = D[0][0]; A.step(`Start at ${r} and go up to the root.`, A.arr('descriptions', L)); for (let e; (e = D.findIndex(d => d[1] === r)) >= 0;) { A.step(`${r} is a child of ${D[e][0]}: go up.`, A.arr('descriptions', L, { hl: { [e]: 'cur' } })); r = D[e][0]; } A.step(`${r} is nobody's child: it is the root.`, A.arr('descriptions', L)); const T = A.node(r); (function f(n) { const hl = {}; D.forEach(([p, c, l], i) => { if (p === n.val) { n[l ? 'left' : 'right'] = A.node(c); hl[i] = 'ok'; } }); A.step(Object.keys(hl).length ? `Scan the list for the children of ${n.val}.` : `${n.val} has no children.`, A.arr('descriptions', L, { hl }), A.tree('tree', T, { hl: { [n.id]: 'cur' } })); if (n.left) f(n.left); if (n.right) f(n.right); })(T); A.step('The tree is complete.', A.tree('Result', T));
}
A.scenario('LeetCode example', '5 descriptions', () => run([[20, 15, 1], [20, 17, 0], [50, 20, 1], [50, 80, 0], [80, 19, 1]]));
""",
        ),
        dict(
            name='Map from value to node',
            idea="Create every node once, link parents with children, and the root is the only node that is nobody's child.",
            approach=r"""
**Nodes on demand.** Look up both values in a map and create missing nodes. Link them, and put the child in a set. The root never appears as a child.

* Time: **O(n)** — constant work per description.
* Space: **O(n)** — map and set.
""",
            code=r"""
class TreeFromDescriptions {
public:
    TreeNode* createBinaryTree(const std::vector<std::vector<int>>& descriptions) {
        MyHashMap<int, TreeNode*> nodes;
        MyHashSet<int> children;
        auto node = [&](int value) {
            TreeNode*& n = nodes[value];
            if (n == nullptr) n = new TreeNode(value);
            return n;
        };
        for (const std::vector<int>& d : descriptions) {
            TreeNode *parent = node(d[0]), *child = node(d[1]);
            if (d[2] == 1) parent->left = child;
            else parent->right = child;
            children.insert(d[1]);
        }
        for (const std::vector<int>& d : descriptions) {
            if (!children.contains(d[0])) return nodes.at(d[0]);
        }
        return nullptr;
    }
};
""",
            trace=r"""
function run(D) {
  const n = {}, ch = new Set(); const V = () => D.map(d => d.join(',')); A.step('Read parent, child, and side (1 = left).', A.arr('descriptions', V())); const roots = () => Object.values(n).filter(x => !ch.has(x.val)); D.forEach(([p, c, l], i) => { n[p] ||= A.node(p); n[c] ||= A.node(c); n[p][l ? 'left' : 'right'] = n[c]; ch.add(c); A.step(`${c} is the ${l ? 'left' : 'right'} child of ${p}.`, A.arr('descriptions', V(), { hl: { [i]: 'cur' } }), roots().map((r, k) => A.tree(roots().length > 1 ? `part ${k + 1}` : 'tree', r, { hl: { [n[p].id]: 'cur', [n[c].id]: 'ok' } }))); }); const r = roots()[0]; A.step(`${r.val} is never a child: it is the root.`, A.tree('Result', r, { hl: { [r.id]: 'ok' } }));
}
A.scenario('LeetCode example', '5 descriptions', () => run([[20, 15, 1], [20, 17, 0], [50, 20, 1], [50, 80, 0], [80, 19, 1]]));
A.scenario('Parts join later', '4 descriptions', () => run([[2, 4, 1], [3, 5, 0], [1, 2, 1], [1, 3, 0]]));
""",
        ),
    ],
)
