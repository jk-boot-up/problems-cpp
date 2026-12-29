#pragma once

#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "tree_node.hpp"

class DuplicateSubtrees {
    MyHashMap<std::string, int> numbers;
    MyHashMap<int, int> count;
    std::vector<TreeNode*> out;

public:
    std::vector<TreeNode*> findDuplicateSubtrees(TreeNode* root) {
        numbers = {};
        count = {};
        out = {};
        number(root);
        return out;
    }

private:
    int number(TreeNode* node) {
        if (node == nullptr) return 0;
        std::string key = std::to_string(number(node->left)) + "," + std::to_string(node->val) + "," +
                          std::to_string(number(node->right));
        numbers.putIfAbsent(key, static_cast<int>(numbers.size()) + 1);
        int id = numbers.at(key);
        if ((++count[id]) == 2) out.push_back(node);
        return id;
    }
};
