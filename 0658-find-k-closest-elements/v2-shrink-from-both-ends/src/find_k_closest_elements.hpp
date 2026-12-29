#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class FindKClosestElements {
public:
    std::vector<int> findClosestElements(const std::vector<int>& arr, int k, int x) {
        int left = 0, right = std::ssize(arr) - 1;
        while (right - left >= k) {
            if (std::abs(arr[left] - x) > std::abs(arr[right] - x)) ++left;
            else --right;
        }
        std::vector<int> out;
        for (int i = left; i <= right; ++i) out.push_back(arr[i]);
        return out;
    }
};
