#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class LongestVowelsInOrder {
public:
    int longestBeautifulSubstring(const std::string& word) {
        int best = 0, n = std::ssize(word);
        for (int i = 0; i < n;) {
            if (word[i] != 'a') {
                ++i;
                continue;
            }
            int start = i, kinds = 0;
            for (char v : std::string("aeiou")) {
                if (i == n || word[i] != v) break;
                ++kinds;
                while (i < n && word[i] == v) ++i;
            }
            if (kinds == 5) best = std::max(best, i - start);
        }
        return best;
    }
};
