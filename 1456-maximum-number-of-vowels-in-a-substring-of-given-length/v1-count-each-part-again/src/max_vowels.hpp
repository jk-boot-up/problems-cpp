#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MaxVowels {
public:
    int maxVowels(const std::string& s, int k) {
        int best = 0;
        for (int start = 0; start + k <= std::ssize(s); ++start) {
            int count = 0;
            for (int i = start; i < start + k; ++i)
                if (static_cast<int>(std::string("aeiou").find(s[i])) >= 0) ++count;
            best = std::max(best, count);
        }
        return best;
    }
};
