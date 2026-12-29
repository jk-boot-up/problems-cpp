#pragma once

#include <iterator>
#include <vector>

class ProductExceptSelf {
public:
    std::vector<int> productExceptSelf(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> answer(n);
        answer[0] = 1;
        for (int i = 1; i < n; ++i) {
            answer[i] = answer[i - 1] * nums[i - 1];
        }
        int suffix = 1;
        for (int i = n - 1; i >= 0; --i) {
            answer[i] *= suffix;
            suffix *= nums[i];
        }
        return answer;
    }
};
