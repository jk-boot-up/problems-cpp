#pragma once

#include <climits>
#include <iterator>
#include <vector>

class NumberGame {
public:
    std::vector<int> numberGame(const std::vector<int>& nums) {
        std::vector<int> left = nums;
        std::vector<int> arr(nums.size());
        for (int i = 0; i < std::ssize(arr); i += 2) {
            int alice = removeSmallest(left), bob = removeSmallest(left);
            arr[i] = bob;
            arr[i + 1] = alice;
        }
        return arr;
    }

private:
    int removeSmallest(std::vector<int>& left) {
        int best = 0;
        for (int i = 1; i < std::ssize(left); ++i)
            if (left[i] < left[best]) best = i;
        int value = left[best];
        left[best] = INT_MAX;
        return value;
    }
};
