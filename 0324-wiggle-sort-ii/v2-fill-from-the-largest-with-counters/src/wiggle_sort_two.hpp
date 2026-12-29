#pragma once

#include <iterator>
#include <vector>

class WiggleSortTwo {
public:
    void wiggleSort(std::vector<int>& nums) {
        std::vector<int> count(5001);
        for (int x : nums) ++count[x];
        int value = 5000;
        for (int start = 1; start >= 0; --start) {
            for (int i = start; i < std::ssize(nums); i += 2) {
                while (count[value] == 0) --value;
                nums[i] = value;
                --count[value];
            }
        }
    }
};
