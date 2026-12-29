#pragma once

#include <cstdlib>
#include <iterator>
#include <random>
#include <utility>
#include <vector>

class EqualElementsBySteps {
public:
    int minMoves2(std::vector<int> nums) {
        int middle = std::ssize(nums) / 2, lo = 0, hi = std::ssize(nums) - 1;
        std::mt19937 random(std::random_device{}());
        while (lo < hi) {
            int pivot = nums[lo + std::uniform_int_distribution<int>(0, hi - lo)(random)], less = lo, more = hi;
            for (int i = lo; i <= more;) {
                if (nums[i] < pivot) swap(nums, i++, less++);
                else if (nums[i] > pivot) swap(nums, i, more--);
                else ++i;
            }
            if (middle < less) hi = less - 1;
            else if (middle > more) lo = more + 1;
            else break;
        }
        int median = nums[middle];
        long long moves = 0;
        for (int x : nums) moves += std::abs(static_cast<long long>(x) - median);
        return static_cast<int>(moves);
    }

private:
    void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
