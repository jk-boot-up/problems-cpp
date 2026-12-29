#include "../src/subtree_of_another_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static SubtreeOfAnotherTree solution;

TEST(examples) {
    expectTrue(solution.isSubtree(TreeNode::of({3, 4, 5, 1, 2}), TreeNode::of({4, 1, 2})));
    expectFalse(solution.isSubtree(TreeNode::of({3, 4, 5, 1, 2, null, null, null, null, 0}), TreeNode::of({4, 1, 2})));
}
