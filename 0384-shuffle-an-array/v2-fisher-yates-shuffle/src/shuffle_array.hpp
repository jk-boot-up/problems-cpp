#pragma once

#include <iterator>
#include <random>
#include <utility>
#include <vector>

class ShuffleArray {
    std::vector<int> original;
    std::mt19937 rnd;

public:
    explicit ShuffleArray(const std::vector<int>& nums, std::mt19937 rnd = std::mt19937(std::random_device{}()))
        : original(nums), rnd(rnd) {}

    std::vector<int> reset() { return original; }

    std::vector<int> shuffle() {
        std::vector<int> a = original;
        for (int i = std::ssize(a) - 1; i > 0; --i) {
            int j = std::uniform_int_distribution<int>(0, i)(rnd);
            std::swap(a[i], a[j]);
        }
        return a;
    }
};
