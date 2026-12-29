#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaxLengthTwoOccurrences {
public:
    int maximumLengthSubstring(const std::string& s) {
        std::vector<int> count(26);
        int best = 0;
        for (int from = 0, to = 0; to < std::ssize(s); ++to) {
            int c = s[to] - 'a';
            ++count[c];
            while (count[c] > 2) --count[s[from++] - 'a'];
            best = std::max(best, to - from + 1);
        }
        return best;
    }
};
