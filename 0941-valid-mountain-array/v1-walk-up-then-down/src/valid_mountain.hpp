#pragma once

#include <iterator>
#include <vector>

class ValidMountain {
public:
    bool validMountainArray(const std::vector<int>& arr) {
        int i = 0, last = std::ssize(arr) - 1;
        while (i < last && arr[i] < arr[i + 1]) ++i;
        if (i == 0 || i == last) return false;
        while (i < last && arr[i] > arr[i + 1]) ++i;
        return i == last;
    }
};
