#include "../src/longest_univalue_path.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LongestUnivaluePath solution;

TEST(examples) {
    expectEqual(2, solution.longestUnivaluePath(TreeNode::of({5, 4, 5, 1, 1, null, 5})));
    expectEqual(2, solution.longestUnivaluePath(TreeNode::of({1, 4, 5, 4, 4, null, 5})));
    expectEqual(0, solution.longestUnivaluePath(nullptr));
    expectEqual(4, solution.longestUnivaluePath(TreeNode::of({1, 1, 1, 1, 1, 1})));
}
