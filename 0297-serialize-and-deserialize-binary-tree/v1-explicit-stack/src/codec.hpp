#pragma once

#include <iterator>
#include <stack>
#include <string>
#include <vector>

#include "string_utils.hpp"
#include "tree_node.hpp"

class Codec {
public:
    std::string serialize(TreeNode* root) {
        std::string out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* node = stack.top();
            stack.pop();
            if (!out.empty()) out += ',';
            out += node == nullptr ? "#" : std::to_string(node->val);
            if (node == nullptr) continue;
            stack.push(node->right);
            stack.push(node->left);
        }
        return out;
    }

    TreeNode* deserialize(const std::string& data) {
        std::vector<std::string> tokens = split(data, ',');
        TreeNode* root = node(tokens[0]);
        std::stack<TreeNode*> open;
        if (root != nullptr) open.push(root);
        bool left = true;
        for (int i = 1; i < std::ssize(tokens); ++i) {
            TreeNode* child = node(tokens[i]);
            if (left) {
                open.top()->left = child;
            } else {
                open.top()->right = child;
                open.pop();
            }
            if (child != nullptr) open.push(child);
            left = child != nullptr;
        }
        return root;
    }

private:
    TreeNode* node(const std::string& token) { return token == "#" ? nullptr : new TreeNode(std::stoi(token)); }
};
