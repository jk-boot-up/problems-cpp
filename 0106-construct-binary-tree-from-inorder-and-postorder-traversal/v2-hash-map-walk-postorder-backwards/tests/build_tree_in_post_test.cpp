#include "../src/build_tree_in_post.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static BuildTreeInPost solution;

TEST(example1) {
    expectEqual({3, 9, 20, std::nullopt, std::nullopt, 15, 7},
                TreeNode::toList(solution.buildTree({9, 3, 15, 20, 7}, {9, 15, 7, 20, 3})));
}

TEST(single) { expectEqual({-1}, TreeNode::toList(solution.buildTree({-1}, {-1}))); }

TEST(rightChain) {
    expectEqual({1, std::nullopt, 2, std::nullopt, 3}, TreeNode::toList(solution.buildTree({1, 2, 3}, {3, 2, 1})));
}
