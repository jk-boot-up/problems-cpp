#pragma once

#include <iterator>
#include <string>
#include <vector>

class PalindromePaths {
public:
    long long countPalindromePaths(const std::vector<int>& parent, const std::string& s) {
        int n = std::ssize(parent);
        std::vector<int> mask(n);
        long long pairs = 0;
        for (int i = 0; i < n; ++i) {
            for (int v = i; v > 0; v = parent[v]) mask[i] ^= 1 << (s[v] - 'a');
            for (int j = 0; j < i; ++j) {
                int odd = mask[i] ^ mask[j];
                if ((odd & (odd - 1)) == 0) ++pairs;
            }
        }
        return pairs;
    }
};
