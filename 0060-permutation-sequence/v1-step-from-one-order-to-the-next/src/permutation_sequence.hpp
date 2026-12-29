#pragma once

#include <iterator>
#include <string>
#include <utility>

class PermutationSequence {
public:
    std::string getPermutation(int n, int k) {
        std::string digits = std::string("123456789").substr(0, n);
        for (int step = 1; step < k; ++step) next(digits);
        return digits;
    }

private:
    void next(std::string& a) {
        int i = std::ssize(a) - 2;
        while (a[i] > a[i + 1]) --i;
        int j = std::ssize(a) - 1;
        while (a[j] < a[i]) --j;
        swap(a, i, j);
        for (int l = i + 1, r = std::ssize(a) - 1; l < r; ++l, --r) swap(a, l, r);
    }

    void swap(std::string& a, int i, int j) { std::swap(a[i], a[j]); }
};
