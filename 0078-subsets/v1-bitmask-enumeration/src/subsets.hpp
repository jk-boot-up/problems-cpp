#pragma once

#include <iterator>
#include <utility>
#include <vector>

class Subsets {
public:
    std::vector<std::vector<int>> subsets(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        for (int mask = 0; mask < (1 << static_cast<int>(nums.size())); ++mask) {
            std::vector<int> s;
            for (int i = 0; i < std::ssize(nums); ++i) {
                if (((mask >> i) & 1) == 1) s.push_back(nums[i]);
            }
            out.push_back(std::move(s));
        }
        return out;
    }
};
