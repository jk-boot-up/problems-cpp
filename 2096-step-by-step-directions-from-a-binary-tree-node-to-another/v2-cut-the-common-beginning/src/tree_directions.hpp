#pragma once

#include <iterator>
#include <string>

#include "tree_node.hpp"

class TreeDirections {
public:
    std::string getDirections(TreeNode* root, int startValue, int destValue) {
        std::string start;
        std::string dest;
        find(root, startValue, start);
        find(root, destValue, dest);
        int common = 0;
        while (common < std::ssize(start) && common < std::ssize(dest) && start[common] == dest[common]) ++common;
        return std::string(std::ssize(start) - common, 'U') + dest.substr(common);
    }

private:
    bool find(TreeNode* node, int value, std::string& path) {
        if (node == nullptr) return false;
        if (node->val == value) return true;
        path += 'L';
        if (find(node->left, value, path)) return true;
        path[std::ssize(path) - 1] = 'R';
        if (find(node->right, value, path)) return true;
        path.pop_back();
        return false;
    }
};
