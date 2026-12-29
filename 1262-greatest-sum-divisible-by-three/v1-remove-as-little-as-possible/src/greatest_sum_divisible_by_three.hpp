#pragma once

#include <algorithm>
#include <vector>

class GreatestSumDivisibleByThree {
public:
    int maxSumDivThree(const std::vector<int>& nums) {
        int none = 100'000, sum = 0;
        std::vector<std::vector<int>> small = {{none, none}, {none, none}, {none, none}};
        for (int x : nums) {
            sum += x;
            std::vector<int>& s = small[x % 3];
            if (x < s[0]) {
                s[1] = s[0];
                s[0] = x;
            } else if (x < s[1]) s[1] = x;
        }
        int r = sum % 3;
        if (r == 0) return sum;
        return std::max(0, sum - std::min(small[r][0], small[3 - r][0] + small[3 - r][1]));
    }
};
