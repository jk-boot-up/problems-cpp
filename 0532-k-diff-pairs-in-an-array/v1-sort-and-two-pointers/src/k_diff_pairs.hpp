#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class KDiffPairs {
public:
    int findPairs(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int pairs = 0;
        for (int l = 0, r = 1; r < std::ssize(a);) {
            if (l == r || a[r] - a[l] < k) ++r;
            else if (a[r] - a[l] > k) ++l;
            else {
                ++pairs;
                do ++l;
                while (l < std::ssize(a) && a[l] == a[l - 1]);
                r = std::max(r, l);
            }
        }
        return pairs;
    }
};
