#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestRepeatingReplacement {
public:
    int characterReplacement(const std::string& s, int k) {
        std::vector<int> count(26);
        int left = 0, maxCount = 0, best = 0;
        for (int right = 0; right < std::ssize(s); ++right) {
            maxCount = std::max(maxCount, ++count[s[right] - 'A']);
            if (right - left + 1 - maxCount > k) --count[s[left++] - 'A'];
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
