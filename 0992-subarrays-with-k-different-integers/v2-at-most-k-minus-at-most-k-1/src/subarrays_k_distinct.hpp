#pragma once

#include <iterator>
#include <vector>

class SubarraysKDistinct {
public:
    int subarraysWithKDistinct(const std::vector<int>& nums, int k) { return atMost(nums, k) - atMost(nums, k - 1); }

private:
    int atMost(const std::vector<int>& nums, int k) {
        std::vector<int> count(nums.size() + 1);
        int left = 0, distinct = 0, total = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            if (count[nums[right]]++ == 0) ++distinct;
            while (distinct > k)
                if (--count[nums[left++]] == 0) --distinct;
            total += right - left + 1;
        }
        return total;
    }
};
