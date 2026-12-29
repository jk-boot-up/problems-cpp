#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxChunksSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        int n = std::ssize(arr), chunks = 1;
        std::vector<int> min = arr;
        for (int i = n - 2; i >= 0; --i) min[i] = std::min(min[i], min[i + 1]);
        for (int i = 0, max = 0; i < n - 1; ++i) {
            max = std::max(max, arr[i]);
            if (max <= min[i + 1]) ++chunks;
        }
        return chunks;
    }
};
