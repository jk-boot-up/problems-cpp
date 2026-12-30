"""109. Convert Sorted List to Binary Search Tree"""

PROBLEM = dict(
    num=109,
    slug='convert-sorted-list-to-binary-search-tree',
    title='Convert Sorted List to Binary Search Tree',
    diff='Medium',
    topic='Divide & Conquer',
    spec=r"""
Convert a sorted singly linked list into a height-balanced BST.

**Example**
```
-10 → -3 → 0 → 5 → 9  →  [0,-3,9,-10,null,5]  (one valid answer)
```

**Constraints**
* `0 <= n <= 2 * 10^4`
""",
    test=r"""
static SortedListToBST solution;

static void inorder(TreeNode* n, std::vector<int>& out) {
    if (n == nullptr) return;
    inorder(n->left, out);
    out.push_back(n->val);
    inorder(n->right, out);
}

static int height(TreeNode* n) { return n == nullptr ? 0 : 1 + std::max(height(n->left), height(n->right)); }

TEST(balancedAndSorted) {
    TreeNode* root = solution.sortedListToBST(ListNode::of({-10, -3, 0, 5, 9}));
    std::vector<int> values;
    inorder(root, values);
    expectEqual({-10, -3, 0, 5, 9}, values);
    expectEqual(3, height(root));
    expectTrue(solution.sortedListToBST(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Find the middle each time',
            idea='Slow and fast pointers find the root of each part.',
            approach=r"""
**Direct translation.** The middle node becomes the root. The part before it forms the left subtree, the part behind it the right one. Each part is walked through again to find its middle.

* Time: **O(n log n)** — all parts of one level have `n` nodes together, and there are `log n` levels.
* Space: **O(log n)** — recursion depth.
""",
            code=r"""
class SortedListToBST {
public:
    TreeNode* sortedListToBST(ListNode* head) { return build(head, nullptr); }

private:
    TreeNode* build(ListNode* from, ListNode* end) {
        if (from == end) return nullptr;
        ListNode* slow = from;
        ListNode* fast = from;
        while (fast != end && fast->next != end) {
            slow = slow->next;
            fast = fast->next->next;
        }
        TreeNode* root = new TreeNode(slow->val);
        root->left = build(from, slow);
        root->right = build(slow->next, end);
        return root;
    }
};
""",
            tc='nlogn',
            sc='logn',
            trace=r"""
function run(L) {
  const N = { r: null }; let w = 0; A.step('The middle of each part becomes a root.', A.list('list', L)); const b = (f, e, set, t) => { if (f === e) return; let s = f, q = f; while (q !== e && q + 1 !== e) { s++; q += 2; w++; } const x = A.node(L[s]); set(x); A.step(`Part ${L.slice(f, e).join(', ')}: ${s - f} step${s - f === 1 ? '' : 's'} to the middle ${L[s]}. It becomes ${t}.`, A.list('list', L, { hl: { ...Object.fromEntries([...Array(e - f).keys()].map(i => [f + i, 'sel'])), [s]: 'cur' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } }), A.vars({ 'steps in total': w })); b(f, s, y => (x.left = y), `the left child of ${L[s]}`); b(s + 1, e, y => (x.right = y), `the right child of ${L[s]}`); }; b(0, L.length, x => (N.r = x), 'the root'); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Five values', '-10 → -3 → 0 → 5 → 9', () => run([-10, -3, 0, 5, 9]));
A.scenario('Seven values', '1 → 2 → … → 7', () => run([1, 2, 3, 4, 5, 6, 7]));
""",
        ),
        dict(
            name='Copy the values first',
            idea='With an array, the middle can be read directly.',
            approach=r"""
**Index instead of walking.** Copy the list into an array. Then each root needs only constant time.

* Time: **O(n)** — copying and one step per node.
* Space: **O(n)** — the array.
""",
            code=r"""
class SortedListToBST {
public:
    TreeNode* sortedListToBST(ListNode* head) {
        std::vector<int> values;
        for (; head != nullptr; head = head->next) values.push_back(head->val);
        return build(values, 0, static_cast<int>(values.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& values, int from, int to) {
        if (from > to) return nullptr;
        int middle = std::midpoint(from, to);
        TreeNode* root = new TreeNode(values[middle]);
        root->left = build(values, from, middle - 1);
        root->right = build(values, middle + 1, to);
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  const N = { r: null }; A.step('Copy the list.', A.list('list', L)); A.step('Now every position can be read directly.', A.arr('values', L)); const b = (f, t, set, w) => { if (f > t) return; const m = (f + t) >> 1, x = A.node(L[m]); set(x); A.step(`${f} to ${t}: the middle ${L[m]} becomes ${w}.`, A.arr('values', L, { range: [f, t], hl: { [m]: 'cur' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } })); b(f, m - 1, y => (x.left = y), `the left child of ${L[m]}`); b(m + 1, t, y => (x.right = y), `the right child of ${L[m]}`); }; b(0, L.length - 1, x => (N.r = x), 'the root'); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Five values', '-10 → -3 → 0 → 5 → 9', () => run([-10, -3, 0, 5, 9]));
A.scenario('Four values', '1 → 2 → 3 → 4', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='In-order simulation',
            idea="Build the tree in in-order: recurse on the left half's size, then consume the list node as the root, then the right half.",
            approach=r"""
**In-order construction.** Count the nodes. `build(lo, hi)` builds the left subtree from `lo..mid-1` first, which advances a shared list
pointer exactly to the middle value; create the root from it, advance, then build the right subtree. No random access is needed.

* Time: **O(n)** — each list node becomes one tree node.
* Space: **O(log n)** — the recursion depth of a balanced tree.
""",
            code=r"""
class SortedListToBST {
    ListNode* cur = nullptr;

public:
    TreeNode* sortedListToBST(ListNode* head) {
        int n = 0;
        for (ListNode* p = head; p != nullptr; p = p->next) ++n;
        cur = head;
        return build(0, n - 1);
    }

private:
    TreeNode* build(int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = std::midpoint(lo, hi);
        TreeNode* left = build(lo, mid - 1);
        TreeNode* root = new TreeNode(cur->val);
        cur = cur->next;
        root->left = left;
        root->right = build(mid + 1, hi);
        return root;
    }
};
""",
            trace=r"""
function run(vals) {
  let ptr = 0, root = null;
  A.step('Build the tree in in-order: the list is consumed left to right, exactly when each value is needed.', A.list('list', vals, { ptr: [[0, 'cur']] }));
  (function build(lo, hi, attach) {
    if (lo > hi) return;
    const mid = (lo + hi) >> 1, node = A.node(null);
    if (!root) root = node; attach(node);
    build(lo, mid - 1, c => (node.left = c));
    node.val = vals[ptr++];
    A.step(`The left part ${lo}..${mid - 1} is done, so the list pointer is at ${node.val}: it becomes the root of ${lo}..${hi}.`, A.list('list', vals, { ptr: ptr < vals.length ? [[ptr, 'cur']] : [], hl: Object.fromEntries([...Array(ptr)].map((_, t) => [t, 'ok'])) }), A.tree('tree', root, { hl: { [node.id]: 'cur' } }));
    build(mid + 1, hi, c => (node.right = c));
  })(0, vals.length - 1, () => {});
}
A.scenario('Five values', '-10 → -3 → 0 → 5 → 9', () => run([-10, -3, 0, 5, 9]));
""",
        ),
    ],
)
