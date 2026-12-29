#pragma once

#include <algorithm>
#include <vector>

#include "tree_node.hpp"

class DistanceK {
    std::vector<int> found;

public:
    std::vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        found = {};
        search(root, target, k);
        std::sort(found.begin(), found.end());
        return found;
    }

private:
    int search(TreeNode* node, TreeNode* target, int k) {
        if (node == nullptr) return -1;
        if (node == target) {
            collect(node, k);
            return 0;
        }
        int left = search(node->left, target, k);
        int right = left >= 0 ? -1 : search(node->right, target, k);
        if (left < 0 && right < 0) return -1;
        int distance = std::max(left, right) + 1;
        if (distance == k) found.push_back(node->val);
        else collect(left >= 0 ? node->right : node->left, k - distance - 1);
        return distance;
    }

    void collect(TreeNode* node, int depth) {
        if (node == nullptr || depth < 0) return;
        if (depth == 0) found.push_back(node->val);
        collect(node->left, depth - 1);
        collect(node->right, depth - 1);
    }
};
