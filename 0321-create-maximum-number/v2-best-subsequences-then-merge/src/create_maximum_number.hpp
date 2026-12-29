#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CreateMaximumNumber {
public:
    std::vector<int> maxNumber(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        std::vector<int> best(k);
        for (int i = std::max(0, k - static_cast<int>(nums2.size())); i <= std::min(k, static_cast<int>(nums1.size()));
             ++i) {
            std::vector<int> c = merge(largest(nums1, i), largest(nums2, k - i));
            if (greater(c, 0, best, 0)) best = c;
        }
        return best;
    }

private:
    /** The largest subsequence of length size. */
    std::vector<int> largest(const std::vector<int>& a, int size) {
        std::vector<int> stack(size);
        int top = 0, spare = std::ssize(a) - size;
        for (int x : a) {
            while (top > 0 && spare > 0 && stack[top - 1] < x) {
                --top;
                --spare;
            }
            if (top < size) stack[top++] = x;
            else --spare;
        }
        return stack;
    }

    std::vector<int> merge(const std::vector<int>& a, const std::vector<int>& b) {
        std::vector<int> out(a.size() + b.size());
        for (int k = 0, i = 0, j = 0; k < std::ssize(out); ++k) out[k] = greater(a, i, b, j) ? a[i++] : b[j++];
        return out;
    }

    bool greater(const std::vector<int>& a, int i, const std::vector<int>& b, int j) {
        while (i < std::ssize(a) && j < std::ssize(b) && a[i] == b[j]) {
            ++i;
            ++j;
        }
        return j == std::ssize(b) || (i < std::ssize(a) && a[i] > b[j]);
    }
};
