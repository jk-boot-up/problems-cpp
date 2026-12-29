#pragma once

#include <iterator>
#include <vector>

class FrequencySort {
public:
    std::vector<int> frequencySort(const std::vector<int>& nums) {
        std::vector<int> count(201);
        std::vector<int> out(nums.size());
        for (int x : nums) ++count[x + 100];
        for (int k = 0; k < std::ssize(out);) {
            int best = -1;
            for (int v = 0; v < 201; ++v)
                if (count[v] > 0 && (best < 0 || count[v] <= count[best])) best = v;
            for (; count[best] > 0; --count[best]) out[k++] = best - 100;
        }
        return out;
    }
};
