#pragma once

#include <iterator>
#include <vector>

class DiagonalTraverseII {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& nums) {
        std::vector<std::vector<int>> buckets;
        int total = 0;
        for (int i = std::ssize(nums) - 1; i >= 0; --i) {
            const std::vector<int>& row = nums[i];
            for (int j = 0; j < std::ssize(row); ++j) {
                while (std::ssize(buckets) <= i + j) buckets.emplace_back();
                buckets[i + j].push_back(row[j]);
                ++total;
            }
        }
        std::vector<int> out(total);
        int k = 0;
        for (const std::vector<int>& b : buckets)
            for (int v : b) out[k++] = v;
        return out;
    }
};
