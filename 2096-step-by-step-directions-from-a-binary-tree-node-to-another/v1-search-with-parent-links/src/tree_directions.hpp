#pragma once

#include <algorithm>
#include <queue>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "tree_node.hpp"

class TreeDirections {
public:
    std::string getDirections(TreeNode* root, int startValue, int destValue) {
        MyHashMap<TreeNode*, TreeNode*> parent;
        TreeNode* start = link(root, nullptr, parent, startValue);
        MyHashMap<TreeNode*, TreeNode*> from;
        MyHashMap<TreeNode*, char> letter;
        std::queue<TreeNode*> queue;
        queue.push(start);
        from[start] = start;
        while (true) {
            TreeNode* n = queue.front();
            queue.pop();
            if (n->val == destValue) {
                std::string way;
                for (; n != start; n = from.at(n)) way += letter.at(n);
                std::reverse(way.begin(), way.end());
                return way;
            }
            std::vector<TreeNode*> next = {n->left, n->right, parent.getOrDefault(n, nullptr)};
            for (int i = 0; i < 3; ++i) {
                if (next[i] == nullptr || from.contains(next[i])) continue;
                from[next[i]] = n;
                letter[next[i]] = std::string("LRU")[i];
                queue.push(next[i]);
            }
        }
    }

private:
    TreeNode* link(TreeNode* node, TreeNode* up, MyHashMap<TreeNode*, TreeNode*>& parent, int value) {
        if (node == nullptr) return nullptr;
        parent[node] = up;
        TreeNode* l = link(node->left, node, parent, value);
        TreeNode* r = link(node->right, node, parent, value);
        return node->val == value ? node : l != nullptr ? l : r;
    }
};
