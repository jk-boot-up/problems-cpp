#include "../src/build_tree_pre_in.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static BuildTreePreIn solution;

TEST(example1) {
    expectEqual({3, 9, 20, std::nullopt, std::nullopt, 15, 7},
                TreeNode::toList(solution.buildTree({3, 9, 20, 15, 7}, {9, 3, 15, 20, 7})));
}

TEST(single) { expectEqual({-1}, TreeNode::toList(solution.buildTree({-1}, {-1}))); }

TEST(leftChain) { expectEqual({3, 2, std::nullopt, 1}, TreeNode::toList(solution.buildTree({3, 2, 1}, {1, 2, 3}))); }
