#pragma once

#include <iterator>
#include <utility>
#include <vector>

class SortAnArray {
public:
    std::vector<int> sortArray(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int n = std::ssize(a);
        for (int i = n / 2 - 1; i >= 0; --i) siftDown(a, i, n);
        for (int end = n - 1; end > 0; --end) {
            swap(a, 0, end);
            siftDown(a, 0, end);
        }
        return a;
    }

private:
    static void siftDown(std::vector<int>& a, int i, int n) {
        while (true) {
            int largest = i, l = 2 * i + 1, r = l + 1;
            if (l < n && a[l] > a[largest]) largest = l;
            if (r < n && a[r] > a[largest]) largest = r;
            if (largest == i) return;
            swap(a, i, largest);
            i = largest;
        }
    }

    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
