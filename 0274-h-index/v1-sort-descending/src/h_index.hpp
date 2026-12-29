#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HIndex {
public:
    int hIndex(const std::vector<int>& citations) {
        std::vector<int> c = citations;
        std::sort(c.begin(), c.end());
        int n = std::ssize(c), h = 0;
        while (h < n && c[n - 1 - h] > h) {
            ++h;
        }
        return h;
    }
};
