"""129. Sum Root to Leaf Numbers"""

PROBLEM = dict(
    num=129,
    slug='sum-root-to-leaf-numbers',
    title='Sum Root to Leaf Numbers',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Every node holds a digit `0-9`. Each root-to-leaf path forms a number (e.g. `1 → 2 → 3` is `123`). Return the sum of all
these numbers.

**Example 1**
```
Input:  [1,2,3]
Output: 25   (12 + 13)
```

**Example 2**
```
Input:  [4,9,0,5,1]
Output: 1026   (495 + 491 + 40)
```

**Constraints**
* `1 <= n <= 1000`; depth at most 10; answer fits in 32 bits.
""",
    test=r"""
static SumRootToLeaf solution;

TEST(small) { expectEqual(25, solution.sumNumbers(TreeNode::of({1, 2, 3}))); }

TEST(example2) { expectEqual(1026, solution.sumNumbers(TreeNode::of({4, 9, 0, 5, 1}))); }

TEST(single) { expectEqual(7, solution.sumNumbers(TreeNode::of({7}))); }
""",
    versions=[
        dict(
            name='Collect all numbers as text',
            idea='Write down the digits of each path and add the numbers at the end.',
            approach=r"""
**Direct translation.** Each call extends the text of its path by one digit. At a leaf, the text is a complete number. Every node creates a new text, although a single number would be enough.

* Time: **O(n · h)** — one text of length up to `h` per node.
* Space: **O(n · h)** — the texts of all leaves.
""",
            code=r"""
class SumRootToLeaf {
public:
    int sumNumbers(TreeNode* root) {
        std::vector<std::string> numbers;
        collect(root, "", numbers);
        int sum = 0;
        for (const std::string& number : numbers) sum += std::stoi(number);
        return sum;
    }

private:
    void collect(TreeNode* node, const std::string& before, std::vector<std::string>& numbers) {
        if (node == nullptr) return;
        std::string text = before + std::to_string(node->val);
        if (node->left == nullptr && node->right == nullptr) numbers.push_back(text);
        collect(node->left, text, numbers);
        collect(node->right, text, numbers);
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), N = []; A.step('Write down the digits on each way.', A.tree('tree', R)); const f = (x, t, P) => { if (!x) return; t += x.val; P = [...P, x.id]; const l = !x.left && !x.right; if (l) N.push(t); A.step(l ? `Leaf ${x.val}: the number ${t} is complete.` : `Node ${x.val}: the text is "${t}".`, A.tree('tree', R, { hl: Object.fromEntries(P.map(i => [i, l ? 'ok' : 'cur'])) }), A.arr('numbers', N, { noIdx: true })); f(x.left, t, P); f(x.right, t, P); }; f(R, '', []); const s = N.reduce((a, b) => a + +b, 0); A.step(`${N.join(' + ')} = ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Three paths', '[4,9,0,5,1]', () => run([4, 9, 0, 5, 1]));
A.scenario('Two paths', '[1,2,3]', () => run([1, 2, 3]));
""",
        ),
        dict(
            name='DFS carrying the number',
            idea='Carry the number formed so far down the tree (times 10 plus the digit) and add it up at the leaves.',
            approach=r"""
**Pass the prefix down.** `dfs(node, prefix)`: `value = prefix * 10 + node->val`. At a leaf return `value`; otherwise return the sum
of both children's results.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — the recursion stack.
""",
            code=r"""
class SumRootToLeaf {
public:
    int sumNumbers(TreeNode* root) { return dfs(root, 0); }

private:
    int dfs(TreeNode* n, int prefix) {
        if (n == nullptr) return 0;
        int value = prefix * 10 + n->val;
        if (n->left == nullptr && n->right == nullptr) return value;
        return dfs(n->left, value) + dfs(n->right, value);
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr); let total = 0; const done = {};
  A.step('Carry the number formed so far down each path: multiply by 10 and add the digit.', A.tree('tree', root), A.vars({ total }));
  (function dfs(n, pre) {
    if (!n) return;
    const v = pre * 10 + n.val;
    if (!n.left && !n.right) { total += v; done[n.id] = 'ok'; A.step(`Leaf ${n.val}: this path spells ${v}. Running total: ${total}.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'ok' } }), A.vars({ number: v, total })); return; }
    A.step(`At ${n.val}: the number so far is ${pre} × 10 + ${n.val} = ${v}.`, A.tree('tree', root, { hl: { ...done, [n.id]: 'cur' } }), A.vars({ number: v, total }));
    dfs(n.left, v); dfs(n.right, v);
  })(root, 0);
  A.step(`The sum of all root-to-leaf numbers is ${total}.`, A.text('Result', total, 'ok'));
}
A.scenario('Three paths', '[4,9,0,5,1]', () => run([4, 9, 0, 5, 1]));
""",
        ),
    ],
)
