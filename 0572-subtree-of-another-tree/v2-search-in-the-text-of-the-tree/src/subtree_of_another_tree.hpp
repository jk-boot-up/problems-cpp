#pragma once

#include <string>

#include "tree_node.hpp"

class SubtreeOfAnotherTree {
public:
    bool isSubtree(TreeNode* root, TreeNode* subRoot) { return text(root).find(text(subRoot)) != std::string::npos; }

private:
    std::string text(TreeNode* root) {
        std::string out;
        write(root, out);
        return out;
    }

    void write(TreeNode* node, std::string& out) {
        if (node == nullptr) {
            out += ",#";
            return;
        }
        out += ',';
        out += std::to_string(node->val);
        write(node->left, out);
        write(node->right, out);
    }
};
