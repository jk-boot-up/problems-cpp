#pragma once

#include <iterator>
#include <string>
#include <vector>

class LongestCommonPrefix {
public:
    std::string longestCommonPrefix(const std::vector<std::string>& strs) {
        const std::string& first = strs[0];
        for (int c = 0; c < std::ssize(first); ++c) {
            char ch = first[c];
            for (int i = 1; i < std::ssize(strs); ++i) {
                if (c >= std::ssize(strs[i]) || strs[i][c] != ch) {
                    return first.substr(0, c);
                }
            }
        }
        return first;
    }
};
