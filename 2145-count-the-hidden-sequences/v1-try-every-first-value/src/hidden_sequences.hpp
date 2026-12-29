#pragma once

#include <iterator>
#include <vector>

class HiddenSequences {
public:
    int numberOfArrays(const std::vector<int>& differences, int lower, int upper) {
        int count = 0;
        for (int start = lower; start <= upper; ++start) {
            long long value = start;
            bool inside = true;
            for (int i = 0; i < std::ssize(differences) && inside; ++i) {
                value += differences[i];
                inside = value >= lower && value <= upper;
            }
            if (inside) ++count;
        }
        return count;
    }
};
