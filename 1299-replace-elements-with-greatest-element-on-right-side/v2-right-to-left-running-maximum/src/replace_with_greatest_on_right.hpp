#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ReplaceWithGreatestOnRight {
public:
    std::vector<int> replaceElements(const std::vector<int>& arr) {
        std::vector<int> out(arr.size());
        int max = -1;
        for (int i = std::ssize(arr) - 1; i >= 0; --i) {
            out[i] = max;
            max = std::max(max, arr[i]);
        }
        return out;
    }
};
