#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

#include "tree_node.hpp"

class SortedArrayToBST {
    struct Part {
        TreeNode* node;
        int from;
        int to;
    };

public:
    TreeNode* sortedArrayToBST(const std::vector<int>& nums) {
        if (std::ssize(nums) == 0) return nullptr;
        TreeNode* root = new TreeNode(0);
        std::queue<Part> queue;
        queue.push(Part{root, 0, static_cast<int>(nums.size()) - 1});
        while (!queue.empty()) {
            Part part = std::move(queue.front());
            queue.pop();
            int middle = (part.from + part.to) / 2;
            part.node->val = nums[middle];
            if (part.from < middle) {
                part.node->left = new TreeNode(0);
                queue.push(Part{part.node->left, part.from, middle - 1});
            }
            if (middle < part.to) {
                part.node->right = new TreeNode(0);
                queue.push(Part{part.node->right, middle + 1, part.to});
            }
        }
        return root;
    }
};
