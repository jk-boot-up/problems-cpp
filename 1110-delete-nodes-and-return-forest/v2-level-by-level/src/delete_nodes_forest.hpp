#pragma once

#include <queue>
#include <vector>

#include "my_hash_set.hpp"
#include "tree_node.hpp"

class DeleteNodesForest {
public:
    std::vector<TreeNode*> delNodes(TreeNode* root, const std::vector<int>& toDelete) {
        MyHashSet<int> deleted;
        for (int x : toDelete) deleted.insert(x);
        std::vector<TreeNode*> roots;
        if (!deleted.contains(root->val)) roots.push_back(root);
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            TreeNode* node = queue.front();
            queue.pop();
            for (TreeNode* child : std::vector<TreeNode*>{node->left, node->right}) {
                if (child == nullptr) continue;
                queue.push(child);
                if (deleted.contains(child->val)) {
                    if (child == node->left) node->left = nullptr;
                    else node->right = nullptr;
                } else if (deleted.contains(node->val)) {
                    roots.push_back(child);
                }
            }
        }
        return roots;
    }
};
