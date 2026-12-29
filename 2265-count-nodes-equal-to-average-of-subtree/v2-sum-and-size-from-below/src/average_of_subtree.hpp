#pragma once

#include <vector>

#include "tree_node.hpp"

class AverageOfSubtree {
    int count = 0;

public:
    int averageOfSubtree(TreeNode* root) {
        count = 0;
        sumAndSize(root);
        return count;
    }

private:
    std::vector<int> sumAndSize(TreeNode* node) {
        if (node == nullptr) return {0, 0};
        std::vector<int> l = sumAndSize(node->left);
        std::vector<int> r = sumAndSize(node->right);
        int sum = l[0] + r[0] + node->val, size = l[1] + r[1] + 1;
        if (node->val == sum / size) ++count;
        return {sum, size};
    }
};
