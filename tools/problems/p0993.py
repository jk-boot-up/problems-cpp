"""993. Cousins in Binary Tree"""

PROBLEM = dict(
    num=993,
    slug='cousins-in-binary-tree',
    title='Cousins in Binary Tree',
    diff='Easy',
    topic='Binary Tree BFS',
    spec=r"""
Two nodes are cousins if they have the same depth but different parents. All values are different. Return whether the nodes with the values `x` and `y` are cousins.

**Example**
```
[1,2,3,4], x = 4, y = 3             → false
[1,2,3,null,4,null,5], x = 5, y = 4 → true
[1,2,3,null,4], x = 2, y = 3        → false
```

**Constraints**
* `2` to `100` nodes
""",
    test=r"""
static CousinsInTree solution;

TEST(examples) {
    expectFalse(solution.isCousins(TreeNode::of({1, 2, 3, 4}), 4, 3));
    expectTrue(solution.isCousins(TreeNode::of({1, 2, 3, null, 4, null, 5}), 5, 4));
    expectFalse(solution.isCousins(TreeNode::of({1, 2, 3, null, 4}), 2, 3));
    expectFalse(solution.isCousins(TreeNode::of({1, 2}), 1, 2));
}
""",
    versions=[
        dict(
            name='Depth and parent of both',
            idea='Find each node by depth-first search and remember its parent and depth.',
            approach=r"""
**Two facts per node.** One recursion passes parent and depth down and stores them when `x` or `y` is reached. Then compare.

* Time: **O(n)** — each node once.
* Space: **O(h)** — recursion depth; O(n) for a chain.
""",
            code=r"""
class CousinsInTree {
    TreeNode* parentX = nullptr;
    TreeNode* parentY = nullptr;
    int depthX = 0;
    int depthY = 0;

public:
    bool isCousins(TreeNode* root, int x, int y) {
        search(root, nullptr, 0, x, y);
        return depthX == depthY && parentX != parentY;
    }

private:
    void search(TreeNode* node, TreeNode* parent, int depth, int x, int y) {
        if (node == nullptr) return;
        if (node->val == x) {
            parentX = parent;
            depthX = depth;
        }
        if (node->val == y) {
            parentY = parent;
            depthY = depth;
        }
        search(node->left, node, depth + 1, x, y);
        search(node->right, node, depth + 1, x, y);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, x, y) {
  const R = A.mkTree(a), I = {}, S = {}; A.step(`Search ${x} and ${y}.`, A.tree('tree', R)); const f = (n, p, d) => { if (!n) return; const h = n.val === x || n.val === y; if (h) I[n.val] = { p: p ? p.val : '–', d }; S[n.id] = h ? 'ok' : 'sel'; A.step(h ? `${n.val} found: depth ${d}, parent ${I[n.val].p}.` : `Visit ${n.val} at depth ${d}.`, A.tree('tree', R, { hl: { ...S, ...(h ? {} : { [n.id]: 'cur' }) } }), A.map('found', Object.fromEntries(Object.entries(I).map(([k, v]) => [k, `depth ${v.d}, parent ${v.p}`])))); f(n.left, n, d + 1); f(n.right, n, d + 1); }; f(R, null, 0); const o = I[x].d === I[y].d && I[x].p !== I[y].p; A.step(o ? 'Same depth, different parents: cousins.' : I[x].d !== I[y].d ? 'Different depths: no cousins.' : 'Same parent: siblings, no cousins.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Cousins', 'x = 5, y = 4', () => run([1, 2, 3, null, 4, null, 5], 5, 4));
A.scenario('Different depths', 'x = 4, y = 3', () => run([1, 2, 3, 4], 4, 3));
""",
        ),
        dict(
            name='Level by level',
            idea='Cousins appear in the same level but not as children of the same node.',
            approach=r"""
**Breadth-first search.** For each node, check whether its two children are exactly `x` and `y`: then they are siblings. At the end of a level, both must have been found, or none; if only one was, the depths differ.

* Time: **O(n)** — each node at most once.
* Space: **O(n)** — the widest level.
""",
            code=r"""
class CousinsInTree {
public:
    bool isCousins(TreeNode* root, int x, int y) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            int found = 0;
            for (int left = std::ssize(queue); left > 0; --left) {
                TreeNode* node = queue.front();
                queue.pop();
                int children = 0;
                for (TreeNode* child : std::vector<TreeNode*>{node->left, node->right}) {
                    if (child == nullptr) continue;
                    queue.push(child);
                    if (child->val == x || child->val == y) ++children;
                }
                if (children == 2) return false;
                found += children;
            }
            if (found > 0) return found == 2;
        }
        return false;
    }
};
""",
            trace=r"""
function run(a, x, y) {
  const R = A.mkTree(a); let q = [R]; const T = {}; A.step(`Are ${x} and ${y} cousins?`, A.tree('tree', R)); for (let d = 1; q.length; d++) { const n = []; let f = 0; for (const u of q) { const C = [u.left, u.right].filter(Boolean), h = C.filter(c => c.val === x || c.val === y); n.push(...C); f += h.length; if (h.length) h.forEach(c => (T[c.id] = 'ok')); if (C.length) A.step(`Children of ${u.val}: ${C.map(c => c.val).join(' and ')}${h.length === 2 ? ', these are siblings' : h.length ? `, ${h[0].val} is found` : ''}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(C.map(c => [c.id, 'sel'])), ...T, [u.id]: 'cur' } }), A.vars({ depth: d, found: f })); if (h.length === 2) { A.step('No cousins.', A.text('Result', false, 'bad')); return; } } if (f) { A.step(f === 2 ? `Both have depth ${d} and different parents.` : `Only one of them has depth ${d}.`, A.tree('tree', R, { hl: T })); A.step(f === 2 ? 'Cousins.' : 'No cousins.', A.text('Result', f === 2, f === 2 ? 'ok' : 'bad')); return; } q = n; } A.step('No cousins.', A.text('Result', false, 'bad'));
}
A.scenario('Cousins', 'x = 5, y = 4', () => run([1, 2, 3, null, 4, null, 5], 5, 4));
A.scenario('Different depths', 'x = 4, y = 3', () => run([1, 2, 3, 4], 4, 3));
A.scenario('Siblings', 'x = 6, y = 7', () => run([1, 2, 3, 4, 5, 6, 7], 6, 7));
""",
        ),
    ],
)
