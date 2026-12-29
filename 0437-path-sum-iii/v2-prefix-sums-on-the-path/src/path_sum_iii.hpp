#pragma once

#include "my_hash_map.hpp"
#include "tree_node.hpp"

class PathSumIII {
    MyHashMap<long long, int> prefix;

public:
    int pathSum(TreeNode* root, int targetSum) {
        prefix[0LL] = 1;
        return dfs(root, 0LL, targetSum);
    }

private:
    int dfs(TreeNode* n, long long sum, int target) {
        if (n == nullptr) return 0;
        sum += n->val;
        int count = prefix.getOrDefault(sum - target, 0);
        ++prefix[sum];
        count += dfs(n->left, sum, target) + dfs(n->right, sum, target);
        --prefix[sum];
        return count;
    }
};
