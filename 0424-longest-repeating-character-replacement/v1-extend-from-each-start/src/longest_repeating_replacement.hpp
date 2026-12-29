#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestRepeatingReplacement {
public:
    int characterReplacement(const std::string& s, int k) {
        int best = 0;
        for (int start = 0; start < std::ssize(s); ++start) {
            std::vector<int> count(26);
            int most = 0;
            for (int end = start; end < std::ssize(s); ++end) {
                most = std::max(most, ++count[s[end] - 'A']);
                int length = end - start + 1;
                if (length - most > k) break;
                best = std::max(best, length);
            }
        }
        return best;
    }
};
