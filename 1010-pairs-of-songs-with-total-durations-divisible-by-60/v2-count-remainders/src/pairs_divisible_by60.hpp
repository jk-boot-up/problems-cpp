#pragma once

#include <vector>

class PairsDivisibleBy60 {
public:
    int numPairsDivisibleBy60(const std::vector<int>& time) {
        std::vector<int> count(60);
        int pairs = 0;
        for (int t : time) {
            pairs += count[(60 - t % 60) % 60];
            ++count[t % 60];
        }
        return pairs;
    }
};
