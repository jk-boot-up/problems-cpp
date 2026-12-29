#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CreateMaximumNumber {
    std::vector<int> best;

public:
    std::vector<int> maxNumber(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        best.clear();
        std::vector<int> out(k);
        pick(nums1, 0, nums2, 0, out, 0);
        return best;
    }

private:
    void pick(const std::vector<int>& a, int i, const std::vector<int>& b, int j, std::vector<int>& out, int size) {
        int k = std::ssize(out);
        if (size == k) {
            best = std::max(best, out);  // vectors compare element by element
            return;
        }
        int spare = std::ssize(a) - i + std::ssize(b) - j - (k - size), top = -1;
        for (int x = i; x < std::ssize(a) && x - i <= spare; ++x) top = std::max(top, a[x]);
        for (int x = j; x < std::ssize(b) && x - j <= spare; ++x) top = std::max(top, b[x]);
        out[size] = top;
        for (int x = i; x < std::ssize(a) && x - i <= spare; ++x) {
            if (a[x] == top) pick(a, x + 1, b, j, out, size + 1);
        }
        for (int x = j; x < std::ssize(b) && x - j <= spare; ++x) {
            if (b[x] == top) pick(a, i, b, x + 1, out, size + 1);
        }
    }
};
