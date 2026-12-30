#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class SortAnArray {
public:
    std::vector<int> sortArray(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::vector<int> buf(a.size());
        sort(a, buf, 0, static_cast<int>(a.size()) - 1);
        return a;
    }

private:
    void sort(std::vector<int>& a, std::vector<int>& buf, int lo, int hi) {
        if (lo >= hi) return;
        int mid = std::midpoint(lo, hi);
        sort(a, buf, lo, mid);
        sort(a, buf, mid + 1, hi);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid && j <= hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i <= mid) buf[k++] = a[i++];
        while (j <= hi) buf[k++] = a[j++];
        std::copy_n(buf.begin() + lo, hi - lo + 1, a.begin() + lo);
    }
};
