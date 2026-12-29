#pragma once

#include <optional>
#include <vector>

class ThirdMaximum {
public:
    int thirdMax(const std::vector<int>& nums) {
        std::optional<int> first, second, third;
        for (int x : nums) {
            if (first == x || second == x || third == x) continue;
            if (!first || x > *first) {
                third = second;
                second = first;
                first = x;
            } else if (!second || x > *second) {
                third = second;
                second = x;
            } else if (!third || x > *third) {
                third = x;
            }
        }
        return third ? *third : *first;
    }
};
