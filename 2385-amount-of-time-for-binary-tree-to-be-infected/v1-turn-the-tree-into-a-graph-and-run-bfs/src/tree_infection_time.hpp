#pragma once

#include <utility>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"
#include "tree_node.hpp"

class TreeInfectionTime {
public:
    int amountOfTime(TreeNode* root, int start) {
        MyHashMap<int, std::vector<int>> next;
        build(root, nullptr, next);
        MyHashSet<int> sick;
        std::vector<int> layer = {start};
        sick.insert(start);
        int minutes = -1;
        while (!layer.empty()) {
            ++minutes;
            std::vector<int> spread;
            for (int x : layer)
                for (int y : next.at(x))
                    if (sick.insert(y)) spread.push_back(y);
            layer = std::move(spread);
        }
        return minutes;
    }

private:
    void build(TreeNode* n, TreeNode* parent, MyHashMap<int, std::vector<int>>& next) {
        if (n == nullptr) return;
        next[n->val] = {};
        if (parent != nullptr) {
            next.at(n->val).push_back(parent->val);
            next.at(parent->val).push_back(n->val);
        }
        build(n->left, n, next);
        build(n->right, n, next);
    }
};
