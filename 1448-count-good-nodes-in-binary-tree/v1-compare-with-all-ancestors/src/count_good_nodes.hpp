#pragma once

#include <deque>

#include "tree_node.hpp"

class CountGoodNodes {
public:
    int goodNodes(TreeNode* root) {
        std::deque<int> way;
        return count(root, way);
    }

private:
    int count(TreeNode* node, std::deque<int>& way) {
        if (node == nullptr) return 0;
        int good = 1;
        for (int above : way)
            if (above > node->val) good = 0;
        way.push_front(node->val);
        good += count(node->left, way) + count(node->right, way);
        way.pop_front();
        return good;
    }
};
