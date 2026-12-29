#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class CountVowelSubstrings {
public:
    int countVowelSubstrings(const std::string& word) {
        std::vector<int> last(5, -1);
        int runStart = 0, total = 0;
        for (int i = 0; i < std::ssize(word); ++i) {
            int v = static_cast<int>(std::string("aeiou").find(word[i]));
            if (v < 0) {
                runStart = i + 1;
                continue;
            }
            last[v] = i;
            int oldest = i;
            for (int p : last) oldest = std::min(oldest, p);
            total += std::max(0, oldest - runStart + 1);
        }
        return total;
    }
};
