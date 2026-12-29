#pragma once

#include <string>
#include <vector>

#include "tree_node.hpp"

class SumRootToLeaf {
public:
    int sumNumbers(TreeNode* root) {
        std::vector<std::string> numbers;
        collect(root, "", numbers);
        int sum = 0;
        for (const std::string& number : numbers) sum += std::stoi(number);
        return sum;
    }

private:
    void collect(TreeNode* node, const std::string& before, std::vector<std::string>& numbers) {
        if (node == nullptr) return;
        std::string text = before + std::to_string(node->val);
        if (node->left == nullptr && node->right == nullptr) numbers.push_back(text);
        collect(node->left, text, numbers);
        collect(node->right, text, numbers);
    }
};
