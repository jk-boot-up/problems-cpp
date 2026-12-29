#pragma once

#include <iterator>
#include <vector>

class ThreeSubarrays {
public:
    std::vector<int> maxSumOfThreeSubarrays(const std::vector<int>& nums, int k) {
        int a = 0, b = 0, c = 0, one = 0, two = 0, three = 0;
        std::vector<int> first = {0};
        std::vector<int> pair = {0, k};
        std::vector<int> all = {0, k, 2 * k};
        for (int i = 0; i + 2 * k < std::ssize(nums); ++i) {
            a += nums[i];
            b += nums[i + k];
            c += nums[i + 2 * k];
            if (i < k - 1) continue;
            int s = i - k + 1;
            if (a > one) {
                one = a;
                first = {s};
            }
            if (one + b > two) {
                two = one + b;
                pair = {first[0], s + k};
            }
            if (two + c > three) {
                three = two + c;
                all = {pair[0], pair[1], s + 2 * k};
            }
            a -= nums[s];
            b -= nums[s + k];
            c -= nums[s + 2 * k];
        }
        return all;
    }
};
