#pragma once

#include <iterator>
#include <string>
#include <vector>

class StrStr {
public:
    int strStr(const std::string& haystack, const std::string& needle) {
        int m = std::ssize(needle);
        std::vector<int> lps(m);
        for (int i = 1, len = 0; i < m;) {
            if (needle[i] == needle[len]) {
                lps[i++] = ++len;
            } else if (len > 0) {
                len = lps[len - 1];
            } else {
                lps[i++] = 0;
            }
        }
        for (int i = 0, j = 0; i < std::ssize(haystack);) {
            if (haystack[i] == needle[j]) {
                ++i;
                ++j;
                if (j == m) {
                    return i - m;
                }
            } else if (j > 0) {
                j = lps[j - 1];
            } else {
                ++i;
            }
        }
        return -1;
    }
};
