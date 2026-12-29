#include "../src/distribute_coins.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static DistributeCoins solution;

TEST(examples) {
    expectEqual(2, solution.distributeCoins(TreeNode::of({3, 0, 0})));
    expectEqual(3, solution.distributeCoins(TreeNode::of({0, 3, 0})));
    expectEqual(2, solution.distributeCoins(TreeNode::of({1, 0, 2})));
    expectEqual(0, solution.distributeCoins(TreeNode::of({1})));
    expectEqual(4, solution.distributeCoins(TreeNode::of({1, 0, 0, null, 3})));
}
