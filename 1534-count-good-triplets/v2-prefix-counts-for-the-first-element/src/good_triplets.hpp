#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class GoodTriplets {
public:
    int countGoodTriplets(const std::vector<int>& arr, int a, int b, int c) {
        int max = 1000, total = 0;
        std::vector<int> upTo(max + 2);  // upTo[v + 1]: earlier elements with a value of at most v
        for (int j = 0; j < std::ssize(arr); ++j) {
            for (int k = j + 1; k < std::ssize(arr); ++k) {
                if (std::abs(arr[j] - arr[k]) > b) continue;
                int low = std::max(0, std::max(arr[j] - a, arr[k] - c));
                int high = std::min(max, std::min(arr[j] + a, arr[k] + c));
                if (low <= high) total += upTo[high + 1] - upTo[low];
            }
            for (int v = arr[j]; v <= max; ++v) ++upTo[v + 1];
        }
        return total;
    }
};
