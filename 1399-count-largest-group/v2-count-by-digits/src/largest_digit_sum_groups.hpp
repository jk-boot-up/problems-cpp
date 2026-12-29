#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

class LargestDigitSumGroups {
public:
    int countLargestGroup(int n) {
        std::string digits = std::to_string(n);
        std::vector<int> free(9 * digits.size() + 1);
        int own = 0;
        for (char c : digits) {
            std::vector<int> next(free.size());
            for (int s = 0; s < std::ssize(free); ++s)
                for (int d = 0; d < 10 && free[s] > 0; ++d) next[s + d] += free[s];
            for (int d = 0; d < c - '0'; ++d) ++next[own + d];
            own += c - '0';
            free = std::move(next);
        }
        ++free[own];
        --free[0];
        int max = 0, groups = 0;
        for (int size : free) {
            if (size > max) {
                max = size;
                groups = 0;
            }
            if (size == max) ++groups;
        }
        return groups;
    }
};
