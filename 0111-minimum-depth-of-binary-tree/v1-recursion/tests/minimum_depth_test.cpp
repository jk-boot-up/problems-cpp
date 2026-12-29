#include "../src/minimum_depth.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MinimumDepth solution;

TEST(examples) {
    expectEqual(2, solution.minDepth(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual(5, solution.minDepth(TreeNode::of({2, null, 3, null, 4, null, 5, null, 6})));
    expectEqual(0, solution.minDepth(nullptr));
}
