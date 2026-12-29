#pragma once

#include <deque>
#include <utility>
#include <vector>

#include "tree_node.hpp"

class PathSumII {
    struct Way {
        TreeNode* node;
        int left;
        std::vector<int> values;
    };

public:
    std::vector<std::vector<int>> pathSum(TreeNode* root, int targetSum) {
        std::vector<std::vector<int>> out;
        std::deque<Way> queue;
        add(queue, root, targetSum, {});
        while (!queue.empty()) {
            Way way = std::move(queue.front());
            queue.pop_front();
            TreeNode* node = way.node;
            if (node->left == nullptr && node->right == nullptr && way.left == 0) out.push_back(way.values);
            add(queue, node->left, way.left, way.values);
            add(queue, node->right, way.left, way.values);
        }
        return out;
    }

private:
    void add(std::deque<Way>& queue, TreeNode* node, int left, const std::vector<int>& before) {
        if (node == nullptr) return;
        std::vector<int> values = before;
        values.push_back(node->val);
        queue.push_back(Way{node, left - node->val, values});
    }
};
