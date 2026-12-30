#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class FindKClosestElements {
public:
    std::vector<int> findClosestElements(const std::vector<int>& arr, int k, int x) {
        int lo = 0, hi = std::ssize(arr) - k;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        std::vector<int> out;
        for (int i = lo; i < lo + k; ++i) out.push_back(arr[i]);
        return out;
    }
};
