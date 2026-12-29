#pragma once

#include <algorithm>
#include <vector>

#include "tree_node.hpp"

class BinaryTreeCameras {
    static constexpr int INF = 1'000'000;

public:
    int minCameraCover(TreeNode* root) {
        std::vector<int> r = solve(root);
        return std::min(r[0], r[1]);
    }

private:
    /** Returns {camera here, covered by a child, not covered yet}. */
    std::vector<int> solve(TreeNode* node) {
        if (node == nullptr) return {INF, 0, 0};
        std::vector<int> l = solve(node->left);
        std::vector<int> r = solve(node->right);
        int leftSafe = std::min(l[0], l[1]), rightSafe = std::min(r[0], r[1]);
        int camera = 1 + std::min(leftSafe, l[2]) + std::min(rightSafe, r[2]);
        int covered = std::min(l[0] + rightSafe, r[0] + leftSafe);
        return {std::min(camera, INF), std::min(covered, INF), l[1] + r[1]};
    }
};
