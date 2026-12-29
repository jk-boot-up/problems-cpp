#include "../src/cousins_in_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static CousinsInTree solution;

TEST(examples) {
    expectFalse(solution.isCousins(TreeNode::of({1, 2, 3, 4}), 4, 3));
    expectTrue(solution.isCousins(TreeNode::of({1, 2, 3, null, 4, null, 5}), 5, 4));
    expectFalse(solution.isCousins(TreeNode::of({1, 2, 3, null, 4}), 2, 3));
    expectFalse(solution.isCousins(TreeNode::of({1, 2}), 1, 2));
}
