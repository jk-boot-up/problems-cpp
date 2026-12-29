"""437. Path Sum III"""

PROBLEM = dict(
    num=437,
    slug='path-sum-iii',
    title='Path Sum III',
    diff='Medium',
    topic='Binary Tree General',
    spec=r"""
Count the downward paths (from a node to one of its descendants, not necessarily root or leaf) whose values sum to `targetSum`.

**Example**
```
root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8 → 3
```

**Constraints**
* `0 <= n <= 1000`; sums may need 64 bits.
""",
    test=r"""
TEST(examples) {
    expectEqual(3, PathSumIII().pathSum(TreeNode::of({10, 5, -3, 3, 2, null, 11, 3, -2, null, 1}), 8));
    expectEqual(3, PathSumIII().pathSum(TreeNode::of({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1}), 22));
}

TEST(largeValues) {
    expectEqual(0, PathSumIII().pathSum(TreeNode::of({1000000000, 1000000000, null, 294967296, null, 1000000000, null,
                                                      1000000000, null, 1000000000}),
                                        0));
}
""",
    versions=[
        dict(
            name='Start at every node',
            idea='Follow all ways down from each node and count matching sums.',
            approach=r"""
**Two recursions.** The outer one chooses the first node of the path, the inner one extends the path downwards. A hit does not end the search, because negative values can lead to the sum again. The sums need `long long`.

* Time: **O(n · h)** — each node is visited once for each ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class PathSumIII {
public:
    int pathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) return 0;
        return from(root, targetSum) + pathSum(root->left, targetSum) + pathSum(root->right, targetSum);
    }

private:
    int from(TreeNode* node, long long left) {
        if (node == nullptr) return 0;
        left -= node->val;
        return (left == 0 ? 1 : 0) + from(node->left, left) + from(node->right, left);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(V, t) {
  const R = A.mkTree(V); let c = 0, w = 0; A.step(`Every node can be the start of a path with the sum ${t}.`, A.tree('tree', R)); const g = x => { if (!x) return; const S = [], F = []; const f = (y, s, P) => { if (!y) return; w++; s += y.val; P = [...P, y]; S.push(y.id); if (s === t) { c++; F.push(P); } f(y.left, s, P); f(y.right, s, P); }; f(x, 0, []); A.step(`Start ${x.val}: ${F.length ? F.map(P => P.map(n => n.val).join('→')).join(' and ') : 'no hit'}.`, A.tree('tree', R, { hl: { ...Object.fromEntries(S.map(i => [i, 'sel'])), ...Object.fromEntries(F.flat().map(n => [n.id, 'ok'])), ...(F.length ? {} : { [x.id]: 'bad' }) } }), A.vars({ found: c, 'nodes visited': w })); g(x.left); g(x.right); }; g(R); A.step(`${c} path${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Three paths', 'sum 8', () => run([10, 5, -3, 3, 2, null, 11, 3, -2, null, 1], 8));
""",
        ),
        dict(
            name='Prefix sums on the path',
            idea='Prefix sums along the root-to-node path: a downward path ending here sums to target when an earlier prefix equals current − target.',
            approach=r"""
**Prefix-sum counts.** Keep a `MyHashMap` of prefix sums on the current root-to-node path. At each node, add the count of
`prefix - target`, insert the new prefix, recurse, then remove it when backtracking.

* Time: **O(n)** — O(1) map work per node.
* Space: **O(h)** — the map holds one entry per path node, plus the recursion.
""",
            code=r"""
class PathSumIII {
    MyHashMap<long long, int> prefix;

public:
    int pathSum(TreeNode* root, int targetSum) {
        prefix[0LL] = 1;
        return dfs(root, 0LL, targetSum);
    }

private:
    int dfs(TreeNode* n, long long sum, int target) {
        if (n == nullptr) return 0;
        sum += n->val;
        int count = prefix.getOrDefault(sum - target, 0);
        ++prefix[sum];
        count += dfs(n->left, sum, target) + dfs(n->right, sum, target);
        --prefix[sum];
        return count;
    }
};
""",
            trace=r"""
function run(arr, target) {
  const root = A.mkTree(arr), pre = new Map([[0, 1]]), path = []; let count = 0;
  (function dfs(n, sum) {
    if (!n) return;
    sum += n.val; path.push(n.id);
    const hits = pre.get(sum - target) || 0; count += hits;
    pre.set(sum, (pre.get(sum) || 0) + 1);
    A.step(`${n.val}: path sum ${sum}. Earlier prefix ${sum} − ${target} = ${sum - target} occurs ${hits} time${hits === 1 ? '' : 's'}, so ${hits} path${hits === 1 ? '' : 's'} end here.`, A.tree('tree', root, { hl: Object.fromEntries(path.map(id => [id, id === n.id ? 'cur' : 'sel'])) }), A.hashTable('prefix sums on path', pre, { hl: sum - target }), A.vars({ count }));
    dfs(n.left, sum); dfs(n.right, sum);
    pre.set(sum, pre.get(sum) - 1); if (!pre.get(sum)) pre.delete(sum); path.pop();
  })(root, 0);
  A.step(`${count} downward paths sum to ${target}.`, A.text('Result', count, 'ok'));
}
A.scenario('target = 8', '[10,5,-3,3,2,null,11,3,-2,null,1]', () => run([10, 5, -3, 3, 2, null, 11, 3, -2, null, 1], 8));
""",
        ),
    ],
)
