"""297. Serialize and Deserialize Binary Tree"""

PROBLEM = dict(
    num=297,
    slug='serialize-and-deserialize-binary-tree',
    title='Serialize and Deserialize Binary Tree',
    diff='Hard',
    topic='Binary Tree General',
    spec=r"""
Design `serialize(TreeNode*)` → `string` and `deserialize(string)` → `TreeNode*` so that deserializing a serialized tree reproduces it
exactly. Any format is allowed.

**Example**
```
[1,2,3,null,null,4,5] → "1,2,#,#,3,4,#,#,5,#,#" → [1,2,3,null,null,4,5]
```

**Constraints**
* `0 <= n <= 10^4`; `-1000 <= Node.val <= 1000`
""",
    test=r"""
static Codec codec;

TEST(roundTrip) {
    TreeNode* root = TreeNode::of({1, 2, 3, null, null, 4, 5});
    std::string s = codec.serialize(root);
    expectEqual("1,2,#,#,3,4,#,#,5,#,#", s);
    expectEqual(TreeNode::toList(root), TreeNode::toList(codec.deserialize(s)));
}

TEST(empty) { expectTrue(codec.deserialize(codec.serialize(nullptr)) == nullptr); }

TEST(negatives) {
    TreeNode* root = TreeNode::of({-1, null, -2, -3});
    expectEqual(TreeNode::toList(root), TreeNode::toList(codec.deserialize(codec.serialize(root))));
}
""",
    versions=[
        dict(
            name='Explicit stack',
            idea='The same text format, but without recursion.',
            approach=r"""
**Write.** A stack holds the nodes still to be written, empty places included. The right child is pushed first, so the left one is written first.
**Read.** The stack holds nodes whose right child is still missing. Each new token belongs to the top: first as its left child, after a `#` as its right child. A node whose right child has been set leaves the stack. Very deep trees cannot overflow the call stack.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — text and stack.
""",
            code=r"""
class Codec {
public:
    std::string serialize(TreeNode* root) {
        std::string out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* node = stack.top();
            stack.pop();
            if (!out.empty()) out += ',';
            out += node == nullptr ? "#" : std::to_string(node->val);
            if (node == nullptr) continue;
            stack.push(node->right);
            stack.push(node->left);
        }
        return out;
    }

    TreeNode* deserialize(const std::string& data) {
        std::vector<std::string> tokens = split(data, ',');
        TreeNode* root = node(tokens[0]);
        std::stack<TreeNode*> open;
        if (root != nullptr) open.push(root);
        bool left = true;
        for (int i = 1; i < std::ssize(tokens); ++i) {
            TreeNode* child = node(tokens[i]);
            if (left) {
                open.top()->left = child;
            } else {
                open.top()->right = child;
                open.pop();
            }
            if (child != nullptr) open.push(child);
            left = child != nullptr;
        }
        return root;
    }

private:
    TreeNode* node(const std::string& token) { return token == "#" ? nullptr : new TreeNode(std::stoi(token)); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), T = []; let S = [R]; const N = () => A.arr('stack, top first', S.slice().reverse().map(x => (x ? x.val : '#')), { noIdx: true }); A.step('Write: push the root.', A.tree('tree', R), N()); while (S.length) { const x = S.pop(); T.push(x ? String(x.val) : '#'); if (x) S.push(x.right, x.left); A.step(x ? `Write ${x.val} and push both children.` : 'An empty place: write #.', A.tree('tree', R, { hl: x ? { [x.id]: 'cur' } : {} }), N(), A.arr('text', T, { noIdx: true })); } const root = A.node(+T[0]); S = [root]; let l = true; A.step(`Read: ${T[0]} is the root.`, A.arr('text', T, { noIdx: true, hl: { 0: 'cur' } }), A.tree('new tree', root), N()); for (let i = 1; i < T.length; i++) { const x = T[i] === '#' ? null : A.node(+T[i]), p = S.at(-1), w = l ? 'left' : 'right'; if (l) p.left = x; else S.pop().right = x; if (x) S.push(x); l = !!x; A.step(`${T[i]} is the ${w} child of ${p.val}.`, A.arr('text', T, { noIdx: true, hl: { [i]: 'cur' } }), A.tree('new tree', root, { hl: x ? { [x.id]: 'ok' } : {} }), N()); } A.step('The tree is complete again.', A.tree('Result', root));
}
A.scenario('Five nodes', '[1,2,3,null,null,4,5]', () => run([1, 2, 3, null, null, 4, 5]));
""",
        ),
        dict(
            name='Preorder with null markers',
            idea='Write the tree in preorder with a marker for every null child; reading it back in the same order rebuilds it uniquely.',
            approach=r"""
**Preorder + `#`.** Serialize: value, then left subtree, then right subtree, with `#` for null. Deserialize: read tokens in the same order;
`#` returns null, otherwise create the node and build its left then right subtree. An explicit stack avoids deep recursion.

* Time: **O(n)** — each node is written and read once.
* Space: **O(n)** — the string and the stack.
""",
            code=r"""
class Codec {
public:
    std::string serialize(TreeNode* root) {
        std::string out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            if (!out.empty()) out += ',';
            if (n == nullptr) {
                out += '#';
                continue;
            }
            out += std::to_string(n->val);
            stack.push(n->right);
            stack.push(n->left);
        }
        return out;
    }

    TreeNode* deserialize(const std::string& data) {
        std::istringstream in(data);
        return build(in);
    }

private:
    TreeNode* build(std::istringstream& in) {
        std::string token;
        std::getline(in, token, ',');
        if (token == "#") return nullptr;
        auto* n = new TreeNode(std::stoi(token));
        n->left = build(in);
        n->right = build(in);
        return n;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), tokens = [], hl = {};
  (function ser(n) {
    if (!n) { tokens.push('#'); A.step('Empty child: write #.', A.tree('tree', root, { hl }), A.arr('serialized', tokens, { hl: { [tokens.length - 1]: 'dim' } })); return; }
    tokens.push(String(n.val)); hl[n.id] = 'ok';
    A.step(`Write ${n.val}, then its left subtree, then its right subtree.`, A.tree('tree', root, { hl: { ...hl, [n.id]: 'cur' } }), A.arr('serialized', tokens, { hl: { [tokens.length - 1]: 'ok' } }));
    ser(n.left); ser(n.right);
  })(root);
  let i = 0, rebuilt = null;
  (function des(attach) {
    const t = tokens[i++];
    if (t === '#') return;
    const n = A.node(+t); if (!rebuilt) rebuilt = n; attach(n);
    A.step(`Read ${t}: create the node; the next tokens describe its left subtree, then its right.`, A.arr('serialized', tokens, { hl: { [i - 1]: 'cur' } }), A.tree('rebuilt', rebuilt, { hl: { [n.id]: 'cur' } }));
    des(c => (n.left = c)); des(c => (n.right = c));
  })(() => {});
  A.step(`"${tokens.join(',')}" rebuilds exactly the same tree.`, A.tree('rebuilt', rebuilt), A.text('Result', tokens.join(','), 'ok'));
}
A.scenario('Five nodes', '[1,2,3,null,null,4,5]', () => run([1, 2, 3, null, null, 4, 5]));
""",
        ),
    ],
)
