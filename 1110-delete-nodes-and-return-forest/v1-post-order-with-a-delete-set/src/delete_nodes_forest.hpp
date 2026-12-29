#pragma once

#include <vector>

#include "my_hash_set.hpp"
#include "tree_node.hpp"

class DeleteNodesForest {
public:
    std::vector<TreeNode*> delNodes(TreeNode* root, const std::vector<int>& toDelete) {
        MyHashSet<int> del;
        for (int v : toDelete) del.insert(v);
        std::vector<TreeNode*> roots;
        walk(root, true, del, roots);
        return roots;
    }

private:
    TreeNode* walk(TreeNode* node, bool parentGone, const MyHashSet<int>& del, std::vector<TreeNode*>& roots) {
        if (node == nullptr) return nullptr;
        bool gone = del.contains(node->val);
        if (parentGone && !gone) roots.push_back(node);
        node->left = walk(node->left, gone, del, roots);
        node->right = walk(node->right, gone, del, roots);
        return gone ? nullptr : node;
    }
};
