#pragma once

#include <functional>
#include <map>
#include <queue>
#include <utility>
#include <vector>

#include "tree_node.hpp"

class VerticalTraversal {
    using MinHeap = std::priority_queue<int, std::vector<int>, std::greater<>>;
    using Columns = std::map<int, std::map<int, MinHeap>>;  // column -> row -> values

public:
    std::vector<std::vector<int>> verticalTraversal(TreeNode* root) {
        Columns columns;
        fill(root, 0, 0, columns);
        std::vector<std::vector<int>> out;
        for (auto& [col, rows] : columns) {
            std::vector<int> column;
            for (auto& [row, cell] : rows) {
                for (; !cell.empty(); cell.pop()) column.push_back(cell.top());
            }
            out.push_back(std::move(column));
        }
        return out;
    }

private:
    void fill(TreeNode* n, int row, int col, Columns& columns) {
        if (n == nullptr) return;
        columns[col][row].push(n->val);
        fill(n->left, row + 1, col - 1, columns);
        fill(n->right, row + 1, col + 1, columns);
    }
};
