#pragma once

#include <string>
#include <vector>

class SmallestDistinctSubsequence {
public:
    std::string smallestSubsequence(const std::string& s) {
        std::vector<int> ahead(26);
        for (char c : s) ++ahead[c - 'a'];
        std::string stack(26, '\0');
        int size = 0, used = 0;
        for (char c : s) {
            --ahead[c - 'a'];
            if (((used >> (c - 'a')) & 1) == 1) continue;
            while (size > 0 && stack[size - 1] > c && ahead[stack[size - 1] - 'a'] > 0)
                used ^= 1 << (stack[--size] - 'a');
            stack[size++] = c;
            used |= 1 << (c - 'a');
        }
        return stack.substr(0, size);
    }
};
