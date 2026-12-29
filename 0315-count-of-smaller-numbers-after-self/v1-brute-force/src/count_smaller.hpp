#pragma once

#include <iterator>
#include <vector>

class CountSmaller {
public:
    std::vector<int> countSmaller(const std::vector<int>& nums) {
        std::vector<int> out;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int c = 0;
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[j] < nums[i]) ++c;
            out.push_back(c);
        }
        return out;
    }
};
