"""257. Binary Tree Paths"""

PROBLEM = dict(
    num=257,
    slug='binary-tree-paths',
    title='Binary Tree Paths',
    diff='Easy',
    topic='Binary Tree DFS',
    spec=r"""
Return all root-to-leaf paths of a binary tree, in any order, written as `"a->b->c"`.

**Example**
```
[1,2,3,null,5] → ["1->2->5","1->3"]
[1]            → ["1"]
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static BinaryTreePaths solution;

TEST(examples) {
    expectEqual({"1->2->5", "1->3"}, solution.binaryTreePaths(TreeNode::of({1, 2, 3, null, 5})));
    expectEqual({"1"}, solution.binaryTreePaths(TreeNode::of({1})));
    expectEqual({"-1->-2"}, solution.binaryTreePaths(TreeNode::of({-1, -2})));
}
""",
    versions=[
        dict(
            name='Stack with texts',
            idea='Keep each waiting node together with the text of its path.',
            approach=r"""
**Iterative.** A stack holds nodes, a second one the text up to each node. The right child is pushed first, so that the left side is finished first. Each entry carries its whole text.

* Time: **O(n · h)** — one text of length up to `h` per node.
* Space: **O(n · h)** — the texts on the stack.
""",
            code=r"""
class BinaryTreePaths {
public:
    std::vector<std::string> binaryTreePaths(TreeNode* root) {
        std::vector<std::string> out;
        std::stack<TreeNode*> nodes;
        nodes.push(root);
        std::stack<std::string> texts;
        texts.push(std::to_string(root->val));
        while (!nodes.empty()) {
            TreeNode* node = nodes.top();
            nodes.pop();
            std::string text = std::move(texts.top());
            texts.pop();
            if (node->left == nullptr && node->right == nullptr) out.push_back(text);
            for (TreeNode* child : std::vector<TreeNode*>{node->right, node->left}) {
                if (child == nullptr) continue;
                nodes.push(child);
                texts.push(text + "->" + std::to_string(child->val));
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), S = [[R, String(R.val)]], O = []; const W = () => [A.stack('waiting paths', S.map(s => s[1])), A.arr('found', O, { noIdx: true })]; A.step('Begin with the root.', A.tree('tree', R), W()); while (S.length) { const [x, t] = S.pop(), l = !x.left && !x.right; if (l) O.push(t); for (const c of [x.right, x.left]) if (c) S.push([c, `${t}->${c.val}`]); A.step(l ? `${x.val} is a leaf: the path ${t} is complete.` : `${x.val}: extend ${t} by each child.`, A.tree('tree', R, { hl: { [x.id]: l ? 'ok' : 'cur' } }), W()); } A.step(`${O.length} path${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two paths', '[1,2,3,null,5]', () => run([1, 2, 3, null, 5]));
A.scenario('Four levels', '[4,2,6,1,3,null,7]', () => run([4, 2, 6, 1, 3, null, 7]));
""",
        ),
        dict(
            name='DFS carrying the path',
            idea='Carry the path string down; at a leaf, the path is complete.',
            approach=r"""
**DFS.** Pass the path so far into each call. Append the current value; at a leaf, record the path; otherwise recurse into the children
with `"->"` appended. A `std::string` that is trimmed back after each call avoids copying.

* Time: **O(n · h)** — each leaf's path has up to `h` values to write.
* Space: **O(h)** — the recursion and the builder.
""",
            code=r"""
class BinaryTreePaths {
public:
    std::vector<std::string> binaryTreePaths(TreeNode* root) {
        std::vector<std::string> out;
        std::string path;
        dfs(root, path, out);
        return out;
    }

private:
    void dfs(TreeNode* node, std::string& path, std::vector<std::string>& out) {
        if (node == nullptr) return;
        int mark = std::ssize(path);
        if (mark > 0) path += "->";
        path += std::to_string(node->val);
        if (node->left == nullptr && node->right == nullptr) out.push_back(path);
        else {
            dfs(node->left, path, out);
            dfs(node->right, path, out);
        }
        path.resize(mark);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {};
  A.step('Walk down from the root, carrying the path so far.', A.tree('tree', root));
  (function dfs(n, path) {
    if (!n) return;
    const p = path ? `${path}->${n.val}` : `${n.val}`; hl[n.id] = 'cur';
    if (!n.left && !n.right) { out.push(p); hl[n.id] = 'ok'; A.step(`${n.val} is a leaf: record "${p}".`, A.tree('tree', root, { hl }), A.arr('paths', out, { hl: { [out.length - 1]: 'ok' } })); }
    else { A.step(`At ${n.val}, path "${p}". Go to the children.`, A.tree('tree', root, { hl }), A.text('Path', p)); dfs(n.left, p); dfs(n.right, p); hl[n.id] = 'dim'; }
  })(root, '');
  A.step(`${out.length} root-to-leaf path${out.length === 1 ? '' : 's'}.`, A.arr('paths', out));
}
A.scenario('Classic', '[1,2,3,null,5]', () => run([1, 2, 3, null, 5]));
""",
        ),
    ],
)
