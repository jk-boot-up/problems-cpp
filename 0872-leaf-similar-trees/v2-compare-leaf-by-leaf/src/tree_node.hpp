#pragma once

#include <cstddef>
#include <memory>
#include <optional>
#include <queue>
#include <vector>

/** Marks a missing child in TreeNode::of({1, null, 2}). */
inline constexpr std::nullopt_t null = std::nullopt;

/** Binary tree node used by the LeetCode tree problems. */
struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;

    explicit TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}

    // On LeetCode, nobody frees the nodes. Here every node is remembered and freed when the program ends, so the
    // solutions can follow LeetCode's rules, and a leak check reports only real mistakes.
    static void* operator new(std::size_t size) {
        static std::vector<std::unique_ptr<std::byte[]>> nodes;
        return nodes.emplace_back(std::make_unique<std::byte[]>(size)).get();
    }
    static void operator delete(void*) noexcept {}

    /** Builds a tree from LeetCode level-order notation, e.g. of({3, 9, 20, null, null, 15, 7}). */
    static TreeNode* of(const std::vector<std::optional<int>>& values) {
        if (values.empty() || !values[0]) return nullptr;
        auto* root = new TreeNode(*values[0]);
        std::queue<TreeNode*> parents;
        parents.push(root);
        for (std::size_t i = 1; i < values.size() && !parents.empty(); i += 2) {
            TreeNode* parent = parents.front();
            parents.pop();
            if (values[i]) parents.push(parent->left = new TreeNode(*values[i]));
            if (i + 1 < values.size() && values[i + 1]) parents.push(parent->right = new TreeNode(*values[i + 1]));
        }
        return root;
    }

    /** Writes a tree in LeetCode level-order notation, with trailing nulls removed. */
    static std::vector<std::optional<int>> toList(const TreeNode* root) {
        std::vector<std::optional<int>> out;
        std::queue<const TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            const TreeNode* node = queue.front();
            queue.pop();
            if (node == nullptr) {
                out.push_back(null);
                continue;
            }
            out.push_back(node->val);
            queue.push(node->left);
            queue.push(node->right);
        }
        while (!out.empty() && !out.back()) out.pop_back();
        return out;
    }
};
