#pragma once

#include <iterator>
#include <numeric>
#include <random>
#include <vector>

class RandomPickWithWeight {
    std::vector<int> prefix;
    std::mt19937 random;

public:
    explicit RandomPickWithWeight(const std::vector<int>& w, std::mt19937 random = std::mt19937(std::random_device{}()))
        : prefix(w.size()), random(random) {
        std::partial_sum(w.begin(), w.end(), prefix.begin());
    }

    int pickIndex() {
        int dart = std::uniform_int_distribution<int>(1, prefix.back())(random), lo = 0, hi = std::ssize(prefix) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (prefix[mid] < dart) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
