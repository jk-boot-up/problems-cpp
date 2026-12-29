#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxChunksSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        std::vector<int> sorted = arr;
        std::sort(sorted.begin(), sorted.end());
        int chunks = 0;
        long long difference = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            difference += arr[i] - sorted[i];
            if (difference == 0) ++chunks;
        }
        return chunks;
    }
};
