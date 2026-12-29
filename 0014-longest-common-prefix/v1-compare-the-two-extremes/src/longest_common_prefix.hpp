#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestCommonPrefix {
public:
    std::string longestCommonPrefix(const std::vector<std::string>& strs) {
        std::vector<std::string> sorted = strs;
        std::sort(sorted.begin(), sorted.end());
        std::string first = sorted[0];
        std::string last = sorted.back();
        int length = 0;
        while (length < std::ssize(first) && length < std::ssize(last) && first[length] == last[length]) ++length;
        return first.substr(0, length);
    }
};
