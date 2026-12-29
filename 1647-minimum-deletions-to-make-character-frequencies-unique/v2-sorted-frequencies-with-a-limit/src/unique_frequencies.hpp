#pragma once

#include <algorithm>
#include <climits>
#include <string>
#include <vector>

class UniqueFrequencies {
public:
    int minDeletions(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        std::sort(count.begin(), count.end());
        int deletions = 0, limit = INT_MAX;
        for (int i = 25; i >= 0; --i) {
            int keep = std::min(count[i], limit);
            deletions += count[i] - keep;
            limit = std::max(0, keep - 1);
        }
        return deletions;
    }
};
