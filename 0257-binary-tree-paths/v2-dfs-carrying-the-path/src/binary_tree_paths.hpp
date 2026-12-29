#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "tree_node.hpp"

class BinaryTreePaths {
public:
    std::vector<std::string> binaryTreePaths(TreeNode* root) {
        std::vector<std::string> out;
        std::string path;
        dfs(root, path, out);
        return out;
    }

private:
    void dfs(TreeNode* node, std::string& path, std::vector<std::string>& out) {
        if (node == nullptr) return;
        int mark = std::ssize(path);
        if (mark > 0) path += "->";
        path += std::to_string(node->val);
        if (node->left == nullptr && node->right == nullptr) out.push_back(path);
        else {
            dfs(node->left, path, out);
            dfs(node->right, path, out);
        }
        path.resize(mark);
    }
};
