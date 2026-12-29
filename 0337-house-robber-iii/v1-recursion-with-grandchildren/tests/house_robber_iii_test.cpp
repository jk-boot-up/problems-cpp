#include "../src/house_robber_iii.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static HouseRobberIII solution;

TEST(examples) {
    expectEqual(7, solution.rob(TreeNode::of({3, 2, 3, null, 3, null, 1})));
    expectEqual(9, solution.rob(TreeNode::of({3, 4, 5, 1, 3, null, 1})));
}
