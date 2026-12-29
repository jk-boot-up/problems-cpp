#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class PermutationsII {
public:
    std::vector<std::vector<int>> permuteUnique(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        do {
            std::vector<int> copy(a.begin(), a.end());
            out.push_back(copy);
        } while (next(a));
        return out;
    }

private:
    bool next(std::vector<int>& a) {
        int i = std::ssize(a) - 2;
        while (i >= 0 && a[i] >= a[i + 1]) --i;
        if (i < 0) return false;
        int j = std::ssize(a) - 1;
        while (a[j] <= a[i]) --j;
        swap(a, i, j);
        for (int l = i + 1, r = std::ssize(a) - 1; l < r; ++l, --r) swap(a, l, r);
        return true;
    }

    void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
