#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HIndex {
public:
    int hIndex(const std::vector<int>& citations) {
        int n = std::ssize(citations);
        std::vector<int> buckets(n + 1);
        for (int c : citations) {
            ++buckets[std::min(c, n)];
        }
        int papers = 0;
        for (int h = n; h >= 0; --h) {
            papers += buckets[h];
            if (papers >= h) {
                return h;
            }
        }
        return 0;
    }
};
