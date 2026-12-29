#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestDifferentPath {
    std::vector<std::vector<int>> children;
    int best = 0;

public:
    int longestPath(const std::vector<int>& parent, const std::string& s) {
        children = {};
        best = 0;
        for (int i = 0; i < std::ssize(parent); ++i) children.emplace_back();
        for (int i = 1; i < std::ssize(parent); ++i) children[parent[i]].push_back(i);
        chain(0, s);
        return best;
    }

private:
    int chain(int u, const std::string& s) {
        int longest = 0, second = 0;
        for (int v : children[u]) {
            int length = chain(v, s);
            if (s[u] == s[v]) continue;
            if (length > longest) {
                second = longest;
                longest = length;
            } else second = std::max(second, length);
        }
        best = std::max(best, longest + second + 1);
        return longest + 1;
    }
};
