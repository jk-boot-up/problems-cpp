#pragma once

#include <bit>
#include <iterator>
#include <vector>

class SortByBits {
public:
    std::vector<int> sortByBits(std::vector<int> arr) {
        for (int i = 1; i < std::ssize(arr); ++i) {
            int x = arr[i], j = i;
            for (; j > 0 && before(x, arr[j - 1]); --j) arr[j] = arr[j - 1];
            arr[j] = x;
        }
        return arr;
    }

private:
    bool before(int a, int b) {
        int bitsA = std::popcount(static_cast<unsigned>(a)), bitsB = std::popcount(static_cast<unsigned>(b));
        return bitsA != bitsB ? bitsA < bitsB : a < b;
    }
};
