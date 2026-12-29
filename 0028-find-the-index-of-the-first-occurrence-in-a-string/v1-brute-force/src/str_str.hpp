#pragma once

#include <iterator>
#include <string>

class StrStr {
public:
    int strStr(const std::string& haystack, const std::string& needle) {
        int n = std::ssize(haystack), m = std::ssize(needle);
        for (int i = 0; i + m <= n; ++i) {
            int j = 0;
            while (j < m && haystack[i + j] == needle[j]) {
                ++j;
            }
            if (j == m) {
                return i;
            }
        }
        return -1;
    }
};
