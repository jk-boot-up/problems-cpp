#pragma once

#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "tree_node.hpp"

class DuplicateSubtrees {
public:
    std::vector<TreeNode*> findDuplicateSubtrees(TreeNode* root) {
        std::vector<TreeNode*> out;
        MyHashMap<std::string, int> count;
        text(root, count, out);
        return out;
    }

private:
    std::string text(TreeNode* node, MyHashMap<std::string, int>& count, std::vector<TreeNode*>& out) {
        if (node == nullptr) return "#";
        std::string s =
            std::to_string(node->val) + "(" + text(node->left, count, out) + "," + text(node->right, count, out) + ")";
        if ((++count[s]) == 2) out.push_back(node);
        return s;
    }
};
