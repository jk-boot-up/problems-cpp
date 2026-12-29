#pragma once

#include <numeric>
#include <random>
#include <vector>

class RandomPickWithWeight {
    std::vector<int> w;
    std::mt19937 random;
    int total;

public:
    explicit RandomPickWithWeight(const std::vector<int>& w, std::mt19937 random = std::mt19937(std::random_device{}()))
        : w(w), random(random), total(std::accumulate(w.begin(), w.end(), 0)) {}

    int pickIndex() {
        int r = std::uniform_int_distribution<int>(0, total - 1)(random), i = 0;
        while (r >= w[i]) r -= w[i++];
        return i;
    }
};
