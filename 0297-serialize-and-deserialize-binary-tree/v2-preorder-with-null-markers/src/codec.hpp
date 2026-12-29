#pragma once

#include <sstream>
#include <stack>
#include <string>

#include "tree_node.hpp"

class Codec {
public:
    std::string serialize(TreeNode* root) {
        std::string out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            if (!out.empty()) out += ',';
            if (n == nullptr) {
                out += '#';
                continue;
            }
            out += std::to_string(n->val);
            stack.push(n->right);
            stack.push(n->left);
        }
        return out;
    }

    TreeNode* deserialize(const std::string& data) {
        std::istringstream in(data);
        return build(in);
    }

private:
    TreeNode* build(std::istringstream& in) {
        std::string token;
        std::getline(in, token, ',');
        if (token == "#") return nullptr;
        auto* n = new TreeNode(std::stoi(token));
        n->left = build(in);
        n->right = build(in);
        return n;
    }
};
