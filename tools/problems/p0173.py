"""173. Binary Search Tree Iterator"""

PROBLEM = dict(
    num=173,
    slug='binary-search-tree-iterator',
    title='Binary Search Tree Iterator',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Implement an iterator over a BST that returns values in **ascending** (in-order) order:
* `BSTIterator(TreeNode root)`
* `int next()`: the next smallest value (always valid when called)
* `bool hasNext()`

**Example**
```
root = [7,3,15,null,null,9,20]
next() → 3, next() → 7, hasNext() → true, next() → 9, next() → 15, next() → 20, hasNext() → false
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** O(1) average time per call and O(h) memory.
""",
    test=r"""
TEST(example) {
    BSTIterator it(TreeNode::of({7, 3, 15, null, null, 9, 20}));
    expectEqual(3, it.next());
    expectEqual(7, it.next());
    expectTrue(it.hasNext());
    expectEqual(9, it.next());
    expectEqual(15, it.next());
    expectEqual(20, it.next());
    expectFalse(it.hasNext());
}

TEST(single) {
    BSTIterator it(TreeNode::of({1}));
    expectEqual(1, it.next());
    expectFalse(it.hasNext());
}
""",
    versions=[
        dict(
            name='Flatten to a list first',
            idea='Do a full in-order traversal up front; next() just walks the list.',
            approach=r"""
**Precompute.** The constructor collects all values in order into a list; `next` and `hasNext` read it with an index.

* Time: **O(1)** — per call after an O(n) constructor.
* Space: **O(n)** — the full list of values.
""",
            code=r"""
class BSTIterator {
    std::vector<int> values;
    int index = 0;

public:
    explicit BSTIterator(TreeNode* root) { inorder(root); }

private:
    void inorder(TreeNode* n) {
        if (n == nullptr) return;
        inorder(n->left);
        values.push_back(n->val);
        inorder(n->right);
    }

public:
    int next() { return values[index++]; }

    bool hasNext() { return index < std::ssize(values); }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), vals = [];
  (function ino(n) { if (!n) return; ino(n.left); vals.push(n.val); A.step(`In-order visits ${n.val}.`, A.tree('BST', root, { hl: { [n.id]: 'ok' } }), A.arr('values', vals)); ino(n.right); })(root);
  A.step('next() now just reads the list with an index, but the list holds all n values.', A.arr('values', vals, { ptr: [[0, 'index']] }));
}
A.scenario('Example BST', '[7,3,15,null,null,9,20]', () => run([7, 3, 15, null, null, 9, 20]));
""",
        ),
        dict(
            name='Controlled stack',
            idea='Keep a stack of the leftmost path; next() pops a node and pushes the leftmost path of its right child.',
            approach=r"""
**Stack of pending ancestors.** Push the whole left spine from the root. `next()` pops the top (the smallest unvisited value), then
pushes the left spine of its right child.

* Time: **O(1)** — amortized per call: each node is pushed and popped once over the whole iteration.
* Space: **O(h)** — the stack holds at most one root-to-leaf path.
""",
            code=r"""
class BSTIterator {
    std::stack<TreeNode*> stack;

public:
    explicit BSTIterator(TreeNode* root) { pushLeft(root); }

    int next() {
        TreeNode* n = stack.top();
        stack.pop();
        pushLeft(n->right);
        return n->val;
    }

    bool hasNext() { return !stack.empty(); }

private:
    void pushLeft(TreeNode* n) {
        for (; n != nullptr; n = n->left) stack.push(n);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), st = [], out = [], done = {};
  const pushLeft = n => { for (; n; n = n.left) st.push(n); };
  pushLeft(root);
  A.step('The constructor pushes the left spine. The top of the stack is always the next smallest value.', A.tree('BST', root, { hl: Object.fromEntries(st.map(n => [n.id, 'sel'])) }), A.stack('stack', st.map(n => n.val)));
  while (st.length) {
    const n = st.pop(); out.push(n.val); done[n.id] = 'ok';
    pushLeft(n.right);
    A.step(`next() pops ${n.val}${n.right ? ` and pushes the left spine of its right child ${n.right.val}` : ''}.`, A.tree('BST', root, { hl: { ...done, ...Object.fromEntries(st.map(x => [x.id, 'sel'])), [n.id]: 'cur' } }), A.stack('stack', st.map(x => x.val)), A.arr('returned', out));
  }
  A.step('hasNext() is false: the stack is empty. Each node was pushed and popped exactly once.', A.arr('returned', out, { hl: out.map((_, i) => [i, 'ok']) }));
}
A.scenario('Example BST', '[7,3,15,null,null,9,20]', () => run([7, 3, 15, null, null, 9, 20]));
""",
        ),
    ],
)
