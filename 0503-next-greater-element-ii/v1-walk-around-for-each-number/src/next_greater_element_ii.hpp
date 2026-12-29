#pragma once

#include <iterator>
#include <vector>

class NextGreaterElementII {
public:
    std::vector<int> nextGreaterElements(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            out[i] = -1;
            for (int step = 1; step < n; ++step) {
                int next = nums[(i + step) % n];
                if (next > nums[i]) {
                    out[i] = next;
                    break;
                }
            }
        }
        return out;
    }
};
