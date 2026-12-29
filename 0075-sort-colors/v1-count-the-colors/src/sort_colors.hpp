#pragma once

#include <vector>

class SortColors {
public:
    void sortColors(std::vector<int>& nums) {
        std::vector<int> count(3);
        for (int x : nums) ++count[x];
        int i = 0;
        for (int color = 0; color < 3; ++color)
            while (count[color]-- > 0) nums[i++] = color;
    }
};
