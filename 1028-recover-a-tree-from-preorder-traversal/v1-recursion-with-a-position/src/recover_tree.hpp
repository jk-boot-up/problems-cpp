#pragma once

#include <iterator>
#include <string>

#include "tree_node.hpp"

class RecoverTree {
    std::string s;
    int at = 0;

public:
    TreeNode* recoverFromPreorder(const std::string& traversal) {
        s = traversal;
        at = 0;
        return read(0);
    }

private:
    TreeNode* read(int depth) {
        int dashes = 0;
        while (at + dashes < std::ssize(s) && s[at + dashes] == '-') ++dashes;
        if (dashes != depth || at == std::ssize(s)) return nullptr;
        at += dashes;
        int value = 0;
        while (at < std::ssize(s) && s[at] != '-') value = 10 * value + s[at++] - '0';
        TreeNode* node = new TreeNode(value);
        node->left = read(depth + 1);
        node->right = read(depth + 1);
        return node;
    }
};
