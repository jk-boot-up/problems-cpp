#include "../src/average_of_subtree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static AverageOfSubtree solution;

TEST(examples) {
    expectEqual(5, solution.averageOfSubtree(TreeNode::of({4, 8, 5, 0, 1, null, 6})));
    expectEqual(1, solution.averageOfSubtree(TreeNode::of({1})));
    expectEqual(1, solution.averageOfSubtree(TreeNode::of({1, null, 3, null, 9})));
}
