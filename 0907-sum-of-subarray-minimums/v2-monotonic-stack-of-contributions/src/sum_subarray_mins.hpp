#pragma once

#include <iterator>
#include <vector>

class SumSubarrayMins {
public:
    int sumSubarrayMins(const std::vector<int>& arr) {
        int n = std::ssize(arr), top = -1;
        std::vector<int> stack(n);
        long long sum = 0;
        for (int r = 0; r <= n; ++r) {
            while (top >= 0 && (r == n || arr[stack[top]] >= arr[r])) {
                int i = stack[top--], l = top >= 0 ? stack[top] : -1;
                sum += static_cast<long long>(arr[i]) * (i - l) * (r - i);
            }
            if (r < n) stack[++top] = r;
        }
        return static_cast<int>(sum % 1'000'000'007);
    }
};
