#pragma once

#include <vector>

class MaxFrequencyElements {
public:
    int maxFrequencyElements(const std::vector<int>& nums) {
        std::vector<int> count(101);
        int most = 0, total = 0;
        for (int x : nums) {
            int c = ++count[x];
            if (c > most) {
                most = c;
                total = c;
            } else if (c == most) total += c;
        }
        return total;
    }
};
