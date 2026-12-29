#pragma once

#include <iterator>
#include <vector>

class SubarraysAboveAverage {
public:
    int numOfSubarrays(const std::vector<int>& arr, int k, int threshold) {
        std::vector<int> prefix(arr.size() + 1);
        for (int i = 0; i < std::ssize(arr); ++i) prefix[i + 1] = prefix[i] + arr[i];
        int count = 0;
        for (int i = k; i <= std::ssize(arr); ++i)
            if (prefix[i] - prefix[i - k] >= k * threshold) ++count;
        return count;
    }
};
