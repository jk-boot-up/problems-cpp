#pragma once

#include <iterator>
#include <vector>

class ClosestEqualElement {
public:
    std::vector<int> solveQueries(const std::vector<int>& nums, const std::vector<int>& queries) {
        int n = std::ssize(nums);
        std::vector<int> out;
        for (int q : queries) {
            int d = 1;
            while (2 * d <= n && nums[(q + d) % n] != nums[q] && nums[(q - d + n) % n] != nums[q]) ++d;
            out.push_back(2 * d <= n ? d : -1);
        }
        return out;
    }
};
