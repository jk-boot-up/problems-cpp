#include "../src/distance_k.hpp"

#include <algorithm>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static DistanceK solution;

static TreeNode* find(TreeNode* n, int v) {
    if (n == nullptr || n->val == v) return n;
    TreeNode* l = find(n->left, v);
    return l != nullptr ? l : find(n->right, v);
}

static std::vector<int> run(TreeNode* root, int target, int k) {
    std::vector<int> out = solution.distanceK(root, find(root, target), k);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    TreeNode* root = TreeNode::of({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    expectEqual({1, 4, 7}, run(root, 5, 2));
    expectEqual({5}, run(root, 5, 0));
    expectEqual({0, 2, 6, 8}, run(root, 3, 2));
    expectEqual({}, run(TreeNode::of({1}), 1, 3));
    expectEqual({1}, run(root, 7, 4));
}
