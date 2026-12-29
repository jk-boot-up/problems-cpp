#pragma once

#include "tree_node.hpp"

class BinaryTreeCameras {
    static constexpr int UNCOVERED = 0;
    static constexpr int CAMERA = 1;
    static constexpr int COVERED = 2;
    int cameras = 0;

public:
    int minCameraCover(TreeNode* root) {
        cameras = 0;
        if (state(root) == UNCOVERED) ++cameras;
        return cameras;
    }

private:
    int state(TreeNode* node) {
        if (node == nullptr) return COVERED;
        int left = state(node->left), right = state(node->right);
        if (left == UNCOVERED || right == UNCOVERED) {
            ++cameras;
            return CAMERA;
        }
        return left == CAMERA || right == CAMERA ? COVERED : UNCOVERED;
    }
};
