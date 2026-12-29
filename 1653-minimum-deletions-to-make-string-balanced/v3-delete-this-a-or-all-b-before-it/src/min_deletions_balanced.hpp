#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MinDeletionsBalanced {
public:
    int minimumDeletions(const std::string& s) {
        int deletions = 0, b = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == 'b') ++b;
            else deletions = std::min(deletions + 1, b);
        }
        return deletions;
    }
};
