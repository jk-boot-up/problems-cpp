#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class CloseStrings {
public:
    bool closeStrings(const std::string& word1, const std::string& word2) {
        if (std::ssize(word1) != std::ssize(word2)) return false;
        std::vector<int> a(26);
        std::vector<int> b(26);
        for (char c : word1) ++a[c - 'a'];
        for (char c : word2) ++b[c - 'a'];
        for (int i = 0; i < 26; ++i) {
            if ((a[i] == 0) != (b[i] == 0)) return false;
        }
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        return a == b;
    }
};
