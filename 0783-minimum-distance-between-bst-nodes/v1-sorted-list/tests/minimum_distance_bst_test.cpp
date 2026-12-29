#include "../src/minimum_distance_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MinimumDistanceBST solution;

TEST(examples) {
    expectEqual(1, solution.minDiffInBST(TreeNode::of({4, 2, 6, 1, 3})));
    expectEqual(1, solution.minDiffInBST(TreeNode::of({1, 0, 48, null, null, 12, 49})));
    expectEqual(1, solution.minDiffInBST(TreeNode::of({90, 69, null, 49, 89, null, 52})));
}
