#pragma once

#include <iterator>
#include <vector>

class FirstMissingPositive {
public:
    int firstMissingPositive(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int n = std::ssize(a);
        for (int i = 0; i < n; ++i) {
            while (a[i] >= 1 && a[i] <= n && a[a[i] - 1] != a[i]) {
                int j = a[i] - 1, t = a[j];
                a[j] = a[i];
                a[i] = t;
            }
        }
        for (int i = 0; i < n; ++i) {
            if (a[i] != i + 1) return i + 1;
        }
        return n + 1;
    }
};
