#include "../src/longest_zig_zag.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LongestZigZag solution;

TEST(examples) {
    expectEqual(
        3, solution.longestZigZag(TreeNode::of({1, null, 1, 1, 1, null, null, 1, 1, null, 1, null, null, null, 1})));
    expectEqual(4, solution.longestZigZag(TreeNode::of({1, 1, 1, null, 1, null, null, 1, 1, null, 1})));
    expectEqual(0, solution.longestZigZag(TreeNode::of({1})));
}
