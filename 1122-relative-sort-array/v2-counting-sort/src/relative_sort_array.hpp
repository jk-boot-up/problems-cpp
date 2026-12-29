#pragma once

#include <vector>

class RelativeSortArray {
public:
    std::vector<int> relativeSortArray(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        std::vector<int> count(1001);
        std::vector<int> out(arr1.size());
        for (int x : arr1) ++count[x];
        int at = 0;
        for (int x : arr2)
            for (; count[x] > 0; --count[x]) out[at++] = x;
        for (int x = 0; x <= 1000; ++x)
            for (; count[x] > 0; --count[x]) out[at++] = x;
        return out;
    }
};
