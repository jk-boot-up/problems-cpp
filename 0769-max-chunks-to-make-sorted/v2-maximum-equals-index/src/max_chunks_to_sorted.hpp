#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxChunksToSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        int max = 0, chunks = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            max = std::max(max, arr[i]);
            if (max == i) ++chunks;
        }
        return chunks;
    }
};
