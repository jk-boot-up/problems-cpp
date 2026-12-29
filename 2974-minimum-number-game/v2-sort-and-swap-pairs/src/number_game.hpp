#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class NumberGame {
public:
    std::vector<int> numberGame(const std::vector<int>& nums) {
        std::vector<int> arr = nums;
        std::sort(arr.begin(), arr.end());
        for (int i = 0; i < std::ssize(arr); i += 2) {
            std::swap(arr[i], arr[i + 1]);
        }
        return arr;
    }
};
