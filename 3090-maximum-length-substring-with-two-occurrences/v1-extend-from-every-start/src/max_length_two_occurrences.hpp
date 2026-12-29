#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaxLengthTwoOccurrences {
public:
    int maximumLengthSubstring(const std::string& s) {
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            std::vector<int> count(26);
            int j = i;
            while (j < std::ssize(s) && ++count[s[j] - 'a'] <= 2) ++j;
            best = std::max(best, j - i);
        }
        return best;
    }
};
