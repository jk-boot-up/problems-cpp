#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class JumpGame {
public:
    bool canJump(const std::vector<int>& nums) {
        int reach = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (i > reach) {
                return false;
            }
            reach = std::max(reach, i + nums[i]);
            if (reach >= std::ssize(nums) - 1) {
                return true;
            }
        }
        return true;
    }
};
