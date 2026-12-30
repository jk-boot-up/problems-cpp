#pragma once

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

class LongestCommonPrefixOfNumbers {
    struct Node {
        std::array<std::unique_ptr<Node>, 10> next;
    };

public:
    int longestCommonPrefix(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        Node root;
        for (int x : arr1) {
            Node* at = &root;
            for (char c : std::to_string(x)) {
                std::unique_ptr<Node>& next = at->next[c - '0'];
                if (next == nullptr) next = std::make_unique<Node>();
                at = next.get();
            }
        }
        int best = 0;
        for (int y : arr2) {
            Node* at = &root;
            int depth = 0;
            for (char c : std::to_string(y)) {
                at = at->next[c - '0'].get();
                if (at == nullptr) break;
                ++depth;
            }
            best = std::max(best, depth);
        }
        return best;
    }
};
