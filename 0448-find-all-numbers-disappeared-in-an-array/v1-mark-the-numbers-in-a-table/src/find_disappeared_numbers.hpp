#pragma once

#include <iterator>
#include <vector>

class FindDisappearedNumbers {
public:
    std::vector<int> findDisappearedNumbers(const std::vector<int>& nums) {
        std::vector<bool> seen(nums.size() + 1);
        for (int x : nums) seen[x] = true;
        std::vector<int> out;
        for (int x = 1; x <= std::ssize(nums); ++x)
            if (!seen[x]) out.push_back(x);
        return out;
    }
};
