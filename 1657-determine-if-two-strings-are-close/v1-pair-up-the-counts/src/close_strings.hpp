#pragma once

#include <string>
#include <vector>

class CloseStrings {
public:
    bool closeStrings(const std::string& word1, const std::string& word2) {
        std::vector<int> a(26);
        std::vector<int> b(26);
        for (char c : word1) ++a[c - 'a'];
        for (char c : word2) ++b[c - 'a'];
        for (int i = 0; i < 26; ++i)
            if ((a[i] == 0) != (b[i] == 0)) return false;
        for (int count : a) {
            int j = 0;
            while (j < 26 && b[j] != count) ++j;
            if (j == 26) return false;
            b[j] = -1;
        }
        return true;
    }
};
