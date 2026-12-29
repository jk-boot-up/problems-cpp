#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestMountain {
public:
    int longestMountain(const std::vector<int>& arr) {
        int n = std::ssize(arr), best = 0;
        std::vector<int> up(n);
        std::vector<int> down(n);
        for (int i = 1; i < n; ++i)
            if (arr[i - 1] < arr[i]) up[i] = up[i - 1] + 1;
        for (int i = n - 2; i >= 0; --i)
            if (arr[i] > arr[i + 1]) down[i] = down[i + 1] + 1;
        for (int i = 0; i < n; ++i)
            if (up[i] > 0 && down[i] > 0) best = std::max(best, up[i] + down[i] + 1);
        return best;
    }
};
