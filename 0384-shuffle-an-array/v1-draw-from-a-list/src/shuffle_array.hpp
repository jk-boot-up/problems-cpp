#pragma once

#include <iterator>
#include <random>
#include <vector>

class ShuffleArray {
    std::vector<int> original;
    std::mt19937 rnd;

public:
    explicit ShuffleArray(const std::vector<int>& nums, std::mt19937 rnd = std::mt19937(std::random_device{}()))
        : original(nums), rnd(rnd) {}

    std::vector<int> reset() { return original; }

    std::vector<int> shuffle() {
        std::vector<int> rest = original, out;
        while (!rest.empty()) {
            int i = std::uniform_int_distribution<int>(0, std::ssize(rest) - 1)(rnd);
            out.push_back(rest[i]);
            rest.erase(rest.begin() + i);
        }
        return out;
    }
};
