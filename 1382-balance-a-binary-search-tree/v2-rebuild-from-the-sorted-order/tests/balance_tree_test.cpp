#include "../src/balance_tree.hpp"

#include <algorithm>
#include <cstdlib>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static BalanceTree solution;

/** Checks that the tree is balanced, collects its values in order and returns its height. */
static int walk(TreeNode* n, std::vector<int>& order) {
    if (n == nullptr) return 0;
    int l = walk(n->left, order);
    order.push_back(n->val);
    int r = walk(n->right, order);
    expectTrue(std::abs(l - r) <= 1);
    return std::max(l, r) + 1;
}

static void check(int height, TreeNode* root, const std::vector<int>& values) {
    std::vector<int> order;
    expectEqual(height, walk(solution.balanceBST(root), order));
    expectEqual(values, order);
}

TEST(examples) {
    check(3, TreeNode::of({1, null, 2, null, 3, null, 4}), {1, 2, 3, 4});
    check(2, TreeNode::of({2, 1, 3}), {1, 2, 3});
    check(3, TreeNode::of({6, 5, 7, 4, null, null, null, 3}), {3, 4, 5, 6, 7});
    check(1, TreeNode::of({8}), {8});
}
