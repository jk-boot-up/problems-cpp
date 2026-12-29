#pragma once

#include <stack>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"
#include "tree_node.hpp"

class LowestCommonAncestor {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        MyHashMap<TreeNode*, TreeNode*> parent;
        std::stack<TreeNode*> stack;
        stack.push(root);
        parent[root] = nullptr;
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            if (n->left != nullptr) {
                parent[n->left] = n;
                stack.push(n->left);
            }
            if (n->right != nullptr) {
                parent[n->right] = n;
                stack.push(n->right);
            }
        }
        MyHashSet<TreeNode*> ancestors;
        for (TreeNode* a = p; a != nullptr; a = parent.at(a)) ancestors.insert(a);
        TreeNode* b = q;
        while (!ancestors.contains(b)) b = parent.at(b);
        return b;
    }
};
