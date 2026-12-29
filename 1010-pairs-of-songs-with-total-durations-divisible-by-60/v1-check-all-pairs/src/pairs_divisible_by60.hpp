#pragma once

#include <iterator>
#include <vector>

class PairsDivisibleBy60 {
public:
    int numPairsDivisibleBy60(const std::vector<int>& time) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(time); ++i)
            for (int j = i + 1; j < std::ssize(time); ++j)
                if ((time[i] + time[j]) % 60 == 0) ++pairs;
        return pairs;
    }
};
