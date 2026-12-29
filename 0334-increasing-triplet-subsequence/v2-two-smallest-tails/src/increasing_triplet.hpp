#pragma once

#include <climits>
#include <vector>

class IncreasingTriplet {
public:
    bool increasingTriplet(const std::vector<int>& nums) {
        int first = INT_MAX, second = INT_MAX;
        for (int x : nums) {
            if (x <= first) first = x;
            else if (x <= second) second = x;
            else return true;
        }
        return false;
    }
};
