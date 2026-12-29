#include "../src/maximum_level_sum.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MaximumLevelSum solution;

TEST(examples) {
    expectEqual(2, solution.maxLevelSum(TreeNode::of({1, 7, 0, 7, -8, null, null})));
    expectEqual(2, solution.maxLevelSum(TreeNode::of({989, null, 10250, 98693, -89388, null, null, null, -32127})));
}
