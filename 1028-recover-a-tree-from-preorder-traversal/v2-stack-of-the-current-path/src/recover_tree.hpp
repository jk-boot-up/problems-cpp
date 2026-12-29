#pragma once

#include <deque>
#include <iterator>
#include <string>

#include "tree_node.hpp"

class RecoverTree {
public:
    TreeNode* recoverFromPreorder(const std::string& traversal) {
        std::deque<TreeNode*> path;
        for (int i = 0; i < std::ssize(traversal);) {
            int depth = 0, value = 0;
            for (; traversal[i] == '-'; ++i) ++depth;
            for (; i < std::ssize(traversal) && traversal[i] != '-'; ++i) value = 10 * value + traversal[i] - '0';
            TreeNode* node = new TreeNode(value);
            while (std::ssize(path) > depth) path.pop_front();
            if (depth > 0) {
                TreeNode* parent = path.front();
                if (parent->left == nullptr) parent->left = node;
                else parent->right = node;
            }
            path.push_front(node);
        }
        return path.back();
    }
};
