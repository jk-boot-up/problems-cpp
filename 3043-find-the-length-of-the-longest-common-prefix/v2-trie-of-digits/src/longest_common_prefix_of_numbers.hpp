#pragma once

#include <algorithm>
#include <string>
#include <vector>

class LongestCommonPrefixOfNumbers {
    struct Node {
        std::vector<Node*> next = std::vector<Node*>(10);
    };

public:
    int longestCommonPrefix(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        Node* root = new Node();
        for (int x : arr1) {
            Node* at = root;
            for (char c : std::to_string(x)) {
                if (at->next[c - '0'] == nullptr) at->next[c - '0'] = new Node();
                at = at->next[c - '0'];
            }
        }
        int best = 0;
        for (int y : arr2) {
            Node* at = root;
            int depth = 0;
            for (char c : std::to_string(y)) {
                at = at->next[c - '0'];
                if (at == nullptr) break;
                ++depth;
            }
            best = std::max(best, depth);
        }
        return best;
    }
};
