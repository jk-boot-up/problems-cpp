#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>
#include <vector>

class FrequencyDifference {
public:
    int maxDifference(const std::string& s, int k) {
        int best = INT_MIN;
        for (int i = 0; i < std::ssize(s); ++i) {
            std::vector<int> count(5);
            for (int j = i; j < std::ssize(s); ++j) {
                ++count[s[j] - '0'];
                if (j - i + 1 < k) continue;
                int odd = 0, even = INT_MAX;
                for (int c : count) {
                    if (c % 2 == 1) odd = std::max(odd, c);
                    else if (c > 0) even = std::min(even, c);
                }
                if (odd > 0 && even < INT_MAX) best = std::max(best, odd - even);
            }
        }
        return best;
    }
};
