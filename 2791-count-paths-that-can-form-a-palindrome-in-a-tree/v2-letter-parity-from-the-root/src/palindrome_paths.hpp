#pragma once

#include <iterator>
#include <stack>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class PalindromePaths {
    std::vector<int> mask;

public:
    long long countPalindromePaths(const std::vector<int>& parent, const std::string& s) {
        mask.assign(parent.size(), -1);
        mask[0] = 0;
        MyHashMap<int, int> seen;
        long long pairs = 0;
        for (int i = 0; i < std::ssize(mask); ++i) {
            int m = maskOf(i, parent, s);
            pairs += seen.getOrDefault(m, 0);
            for (int bit = 0; bit < 26; ++bit) pairs += seen.getOrDefault(m ^ (1 << bit), 0);
            ++seen[m];
        }
        return pairs;
    }

private:
    int maskOf(int node, const std::vector<int>& parent, const std::string& s) {
        std::stack<int> path;
        for (; mask[node] < 0; node = parent[node]) path.push(node);
        int m = mask[node];
        while (!path.empty()) {
            int next = path.top();
            path.pop();
            m ^= 1 << (s[next] - 'a');
            mask[next] = m;
            node = next;
        }
        return mask[node];
    }
};
