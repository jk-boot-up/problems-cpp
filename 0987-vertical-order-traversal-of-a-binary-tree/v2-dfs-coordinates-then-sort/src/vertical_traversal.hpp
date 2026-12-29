#pragma once

#include <algorithm>
#include <climits>
#include <vector>

#include "tree_node.hpp"

class VerticalTraversal {
public:
    std::vector<std::vector<int>> verticalTraversal(TreeNode* root) {
        std::vector<std::vector<int>> cells;
        collect(root, 0, 0, cells);
        std::stable_sort(cells.begin(), cells.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] != b[1] ? a[1] < b[1] : a[2] < b[2];
        });
        std::vector<std::vector<int>> columns;
        int col = INT_MIN;
        for (const std::vector<int>& c : cells) {
            if (c[0] != col) {
                col = c[0];
                columns.emplace_back();
            }
            columns.back().push_back(c[2]);
        }
        return columns;
    }

private:
    void collect(TreeNode* node, int row, int col, std::vector<std::vector<int>>& cells) {
        if (node == nullptr) return;
        cells.push_back({col, row, node->val});
        collect(node->left, row + 1, col - 1, cells);
        collect(node->right, row + 1, col + 1, cells);
    }
};
