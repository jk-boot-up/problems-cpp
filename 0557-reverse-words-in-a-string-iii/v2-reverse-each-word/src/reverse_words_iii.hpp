#pragma once

#include <iterator>
#include <string>
#include <utility>

class ReverseWordsIII {
public:
    std::string reverseWords(const std::string& s) {
        std::string a = s;
        for (int start = 0; start < std::ssize(a);) {
            int end = start;
            while (end < std::ssize(a) && a[end] != ' ') ++end;
            for (int l = start, r = end - 1; l < r; ++l, --r) {
                std::swap(a[l], a[r]);
            }
            start = end + 1;
        }
        return a;
    }
};
