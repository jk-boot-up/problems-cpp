#pragma once

#include <iterator>
#include <vector>

class ValidMountain {
public:
    bool validMountainArray(const std::vector<int>& arr) {
        int left = 0, right = std::ssize(arr) - 1;
        while (left + 1 < std::ssize(arr) && arr[left] < arr[left + 1]) ++left;
        while (right > 0 && arr[right - 1] > arr[right]) --right;
        return left == right && left > 0 && right < std::ssize(arr) - 1;
    }
};
