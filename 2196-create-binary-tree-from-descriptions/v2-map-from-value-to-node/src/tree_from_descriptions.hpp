#pragma once

#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"
#include "tree_node.hpp"

class TreeFromDescriptions {
public:
    TreeNode* createBinaryTree(const std::vector<std::vector<int>>& descriptions) {
        MyHashMap<int, TreeNode*> nodes;
        MyHashSet<int> children;
        auto node = [&](int value) {
            TreeNode*& n = nodes[value];
            if (n == nullptr) n = new TreeNode(value);
            return n;
        };
        for (const std::vector<int>& d : descriptions) {
            TreeNode *parent = node(d[0]), *child = node(d[1]);
            if (d[2] == 1) parent->left = child;
            else parent->right = child;
            children.insert(d[1]);
        }
        for (const std::vector<int>& d : descriptions) {
            if (!children.contains(d[0])) return nodes.at(d[0]);
        }
        return nullptr;
    }
};
