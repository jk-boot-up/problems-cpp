#pragma once

#include <iterator>
#include <vector>

class FlipThreeToOnes {
public:
    int minOperations(const std::vector<int>& nums) {
        int operations = 0, last = 0, beforeLast = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int now = 1 ^ nums[i] ^ last ^ beforeLast;  // 1 if a group has to start here
            if (now == 1 && i + 2 >= std::ssize(nums)) return -1;
            operations += now;
            beforeLast = last;
            last = now;
        }
        return operations;
    }
};
