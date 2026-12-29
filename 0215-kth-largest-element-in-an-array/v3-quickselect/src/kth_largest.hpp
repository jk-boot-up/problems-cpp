#pragma once

#include <iterator>
#include <random>
#include <utility>
#include <vector>

class KthLargest {
    std::mt19937 random{std::random_device{}()};

public:
    int findKthLargest(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        int target = std::ssize(a) - k, lo = 0, hi = std::ssize(a) - 1;
        while (true) {
            int pivot = a[lo + std::uniform_int_distribution<int>(0, hi - lo)(random)];
            int lt = lo, i = lo, gt = hi;  // a[lo..lt-1] < pivot, a[lt..i-1] == pivot, a[gt+1..hi] > pivot
            while (i <= gt) {
                if (a[i] < pivot) swap(a, lt++, i++);
                else if (a[i] > pivot) swap(a, i, gt--);
                else ++i;
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else return pivot;
        }
    }

private:
    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
