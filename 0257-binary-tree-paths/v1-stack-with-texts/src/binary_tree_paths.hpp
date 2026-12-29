#pragma once

#include <stack>
#include <string>
#include <utility>
#include <vector>

#include "tree_node.hpp"

class BinaryTreePaths {
public:
    std::vector<std::string> binaryTreePaths(TreeNode* root) {
        std::vector<std::string> out;
        std::stack<TreeNode*> nodes;
        nodes.push(root);
        std::stack<std::string> texts;
        texts.push(std::to_string(root->val));
        while (!nodes.empty()) {
            TreeNode* node = nodes.top();
            nodes.pop();
            std::string text = std::move(texts.top());
            texts.pop();
            if (node->left == nullptr && node->right == nullptr) out.push_back(text);
            for (TreeNode* child : std::vector<TreeNode*>{node->right, node->left}) {
                if (child == nullptr) continue;
                nodes.push(child);
                texts.push(text + "->" + std::to_string(child->val));
            }
        }
        return out;
    }
};
