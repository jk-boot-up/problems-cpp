#pragma once

#include <iterator>
#include <vector>

class WindowXSum {
public:
    std::vector<int> findXSum(const std::vector<int>& nums, int k, int x) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        for (int start = 0; start < std::ssize(out); ++start) {
            std::vector<int> count(51);
            for (int i = start; i < start + k; ++i) ++count[nums[i]];
            for (int taken = 0; taken < x; ++taken) {
                int best = 0;
                for (int v = 1; v <= 50; ++v)
                    if (count[v] >= count[best]) best = v;
                out[start] += count[best] * best;
                count[best] = 0;
            }
        }
        return out;
    }
};
