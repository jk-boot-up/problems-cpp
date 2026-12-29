#pragma once

#include <algorithm>
#include <cstdlib>
#include <vector>

class FindKClosestElements {
public:
    std::vector<int> findClosestElements(const std::vector<int>& arr, int k, int x) {
        std::vector<int> list(arr.begin(), arr.end());
        std::stable_sort(list.begin(), list.end(), [&](int a, int b) { return std::abs(a - x) < std::abs(b - x); });
        std::vector<int> closest(list.begin(), list.begin() + k);
        std::sort(closest.begin(), closest.end());
        return closest;
    }
};
