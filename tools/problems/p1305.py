"""1305. All Elements in Two Binary Search Trees"""

PROBLEM = dict(
    num=1305,
    slug='all-elements-in-two-binary-search-trees',
    title='All Elements in Two Binary Search Trees',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Return all values from two BSTs in one ascending list.

**Example**
```
root1 = [2,1,4], root2 = [1,0,3]   → [0,1,1,2,3,4]
root1 = [1,null,8], root2 = [8,1]  → [1,1,8,8]
```

**Constraints**
* `0 <= nodes per tree <= 5000`
""",
    test=r"""
static AllElementsTwoBST solution;

TEST(examples) {
    expectEqual({0, 1, 1, 2, 3, 4}, solution.getAllElements(TreeNode::of({2, 1, 4}), TreeNode::of({1, 0, 3})));
    expectEqual({1, 1, 8, 8}, solution.getAllElements(TreeNode::of({1, null, 8}), TreeNode::of({8, 1})));
    expectEqual({5}, solution.getAllElements(nullptr, TreeNode::of({5})));
    expectEqual({}, solution.getAllElements(nullptr, nullptr));
}
""",
    versions=[
        dict(
            name='Collect and sort',
            idea='Put all values into one list and let the library sort it.',
            approach=r"""
**Without the tree order.** The traversal order does not matter, because everything is sorted afterwards. This also works for trees that are no search trees.

* Time: **O(n log n)** — for `n` nodes in both trees together.
* Space: **O(n)** — the list.
""",
            code=r"""
class AllElementsTwoBST {
public:
    std::vector<int> getAllElements(TreeNode* root1, TreeNode* root2) {
        std::vector<int> all;
        collect(root1, all);
        collect(root2, all);
        std::sort(all.begin(), all.end());
        return all;
    }

private:
    void collect(TreeNode* node, std::vector<int>& all) {
        if (node == nullptr) return;
        all.push_back(node->val);
        collect(node->left, all);
        collect(node->right, all);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(p, q) {
  const P = A.mkTree(p), Q = A.mkTree(q), L = []; const V = h => [A.tree('root1', P, { hl: h }), A.tree('root2', Q, { hl: h }), A.arr('all', L, { noIdx: true })]; A.step('Collect the values of both trees.', V({})); const f = x => { if (!x) return; L.push(x.val); A.step(`Add ${x.val}.`, V({ [x.id]: 'cur' })); f(x.left); f(x.right); }; f(P); f(Q); L.sort((a, b) => a - b); A.step('Sort the list.', A.arr('Result', L));
}
A.scenario('Three nodes each', '[2,1,4] and [1,0,3]', () => run([2, 1, 4], [1, 0, 3]));
A.scenario('Two nodes each', '[1,null,8] and [8,1]', () => run([1, null, 8], [8, 1]));
""",
        ),
        dict(
            name='In-order lists, then merge',
            idea='An in-order walk of each tree is sorted; merge the two sorted lists.',
            approach=r"""
**Two sorted runs.** An in-order traversal of a BST yields its values in order. Collect both (iteratively, with a stack) and merge them
like in merge sort.

* Time: **O(m + n)** — both traversals and the merge handle each node once.
* Space: **O(m + n)** — the lists.
""",
            code=r"""
class AllElementsTwoBST {
public:
    std::vector<int> getAllElements(TreeNode* root1, TreeNode* root2) {
        std::vector<int> a = inorder(root1);
        std::vector<int> b = inorder(root2);
        std::vector<int> out;
        int i = 0, j = 0;
        while (i < std::ssize(a) || j < std::ssize(b)) {
            if (j == std::ssize(b) || (i < std::ssize(a) && a[i] <= b[j])) out.push_back(a[i++]);
            else out.push_back(b[j++]);
        }
        return out;
    }

private:
    std::vector<int> inorder(TreeNode* root) {
        std::vector<int> out;
        std::stack<TreeNode*> stack;
        for (TreeNode* cur = root; cur != nullptr || !stack.empty();) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            out.push_back(cur->val);
            cur = cur->right;
        }
        return out;
    }
};
""",
            trace=r"""
function run(x, y) {
  const r1 = A.mkTree(x), r2 = A.mkTree(y), ino = n => (n ? [...ino(n.left), n.val, ...ino(n.right)] : []);
  const a = ino(r1), b = ino(r2), out = []; let i = 0, j = 0;
  A.step('Each BST read in order is already sorted.', A.tree('tree 1', r1), A.tree('tree 2', r2));
  A.step('In-order lists of both trees.', A.arr('tree 1', a), A.arr('tree 2', b));
  while (i < a.length || j < b.length) {
    const fromA = j === b.length || (i < a.length && a[i] <= b[j]); out.push(fromA ? a[i] : b[j]);
    A.step(`Take ${out[out.length - 1]} from tree ${fromA ? 1 : 2}.`, A.arr('tree 1', a, { hl: fromA ? { [i]: 'ok' } : {}, ptr: i < a.length ? { [i]: 'i' } : {} }), A.arr('tree 2', b, { hl: fromA ? {} : { [j]: 'ok' }, ptr: j < b.length ? { [j]: 'j' } : {} }), A.arr('merged', out));
    if (fromA) i++; else j++;
  }
  A.step(`Merged: [${out}].`, A.arr('merged', out));
}
A.scenario('Example', '[2,1,4] and [1,0,3]', () => run([2, 1, 4], [1, 0, 3]));
""",
        ),
    ],
)
