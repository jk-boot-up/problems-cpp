#pragma once

#include <deque>
#include <iterator>
#include <stack>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"
#include "tree_node.hpp"

class DistanceK {
public:
    std::vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        MyHashMap<TreeNode*, TreeNode*> parent;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            for (TreeNode* c : {n->left, n->right}) {
                if (c != nullptr) {
                    parent[c] = n;
                    stack.push(c);
                }
            }
        }
        MyHashSet<TreeNode*> seen;
        std::deque<TreeNode*> queue = {target};
        seen.insert(target);
        for (int d = 0; d < k && !queue.empty(); ++d) {
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop_front();
                for (TreeNode* m : {n->left, n->right, parent.getOrDefault(n, nullptr)}) {
                    if (m != nullptr && seen.insert(m)) queue.push_back(m);
                }
            }
        }
        std::vector<int> out;
        for (TreeNode* n : queue) out.push_back(n->val);
        return out;
    }
};
