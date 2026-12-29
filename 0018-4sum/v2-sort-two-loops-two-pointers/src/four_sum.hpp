#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FourSum {
public:
    std::vector<std::vector<int>> fourSum(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        int n = std::ssize(a);
        for (int i = 0; i < n - 3; ++i) {
            if (i > 0 && a[i] == a[i - 1]) continue;
            for (int j = i + 1; j < n - 2; ++j) {
                if (j > i + 1 && a[j] == a[j - 1]) continue;
                int l = j + 1, r = n - 1;
                while (l < r) {
                    long long sum = static_cast<long long>(a[i]) + a[j] + a[l] + a[r];
                    if (sum < target) ++l;
                    else if (sum > target) --r;
                    else {
                        out.push_back({a[i], a[j], a[l], a[r]});
                        while (l < r && a[l] == a[l + 1]) ++l;
                        while (l < r && a[r] == a[r - 1]) --r;
                        ++l;
                        --r;
                    }
                }
            }
        }
        return out;
    }
};
