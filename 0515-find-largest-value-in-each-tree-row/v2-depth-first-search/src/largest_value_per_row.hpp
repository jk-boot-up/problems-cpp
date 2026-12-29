#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class LargestValuePerRow {
public:
    std::vector<int> largestValues(TreeNode* root) {
        std::vector<int> largest;
        visit(root, 0, largest);
        return largest;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<int>& largest) {
        if (node == nullptr) return;
        if (depth == std::ssize(largest)) largest.push_back(node->val);
        else largest[depth] = std::max(largest[depth], node->val);
        visit(node->left, depth + 1, largest);
        visit(node->right, depth + 1, largest);
    }
};
