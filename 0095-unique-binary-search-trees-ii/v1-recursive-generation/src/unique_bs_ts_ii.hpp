#pragma once

#include <vector>

#include "tree_node.hpp"

class UniqueBSTsII {
public:
    std::vector<TreeNode*> generateTrees(int n) { return build(1, n); }

private:
    std::vector<TreeNode*> build(int lo, int hi) {
        std::vector<TreeNode*> out;
        if (lo > hi) {
            out.push_back(nullptr);
            return out;
        }
        for (int r = lo; r <= hi; ++r) {
            for (TreeNode* left : build(lo, r - 1)) {
                for (TreeNode* right : build(r + 1, hi)) out.push_back(new TreeNode(r, left, right));
            }
        }
        return out;
    }
};
