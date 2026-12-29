#pragma once

#include <iterator>
#include <vector>

class SetMismatch {
public:
    std::vector<int> findErrorNums(const std::vector<int>& nums) {
        std::vector<int> out(2);
        for (int x = 1; x <= std::ssize(nums); ++x) {
            int count = 0;
            for (int y : nums)
                if (y == x) ++count;
            if (count == 2) out[0] = x;
            if (count == 0) out[1] = x;
        }
        return out;
    }
};
