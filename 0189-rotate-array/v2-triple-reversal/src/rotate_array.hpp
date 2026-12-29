#pragma once

#include <iterator>
#include <vector>

class RotateArray {
public:
    void rotate(std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        k %= n;
        reverse(nums, 0, n - 1);
        reverse(nums, 0, k - 1);
        reverse(nums, k, n - 1);
    }

private:
    static void reverse(std::vector<int>& a, int lo, int hi) {
        while (lo < hi) {
            int t = a[lo];
            a[lo++] = a[hi];
            a[hi--] = t;
        }
    }
};
