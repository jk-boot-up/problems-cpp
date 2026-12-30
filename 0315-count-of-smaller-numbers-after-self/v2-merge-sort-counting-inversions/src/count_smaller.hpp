#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class CountSmaller {
public:
    std::vector<int> countSmaller(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> idx(n);
        std::vector<int> count(n);
        std::vector<int> buf(n);
        for (int i = 0; i < n; ++i) idx[i] = i;
        sort(nums, idx, buf, count, 0, n - 1);
        std::vector<int> out(count.begin(), count.end());
        return out;
    }

private:
    void sort(const std::vector<int>& nums, std::vector<int>& idx, std::vector<int>& buf, std::vector<int>& count,
              int lo, int hi) {
        if (lo >= hi) return;
        int mid = std::midpoint(lo, hi);
        sort(nums, idx, buf, count, lo, mid);
        sort(nums, idx, buf, count, mid + 1, hi);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid || j <= hi) {
            if (j > hi || (i <= mid && nums[idx[i]] <= nums[idx[j]])) {
                count[idx[i]] += j - (mid + 1);
                buf[k++] = idx[i++];
            } else {
                buf[k++] = idx[j++];
            }
        }
        std::copy_n(buf.begin() + lo, hi - lo + 1, idx.begin() + lo);
    }
};
