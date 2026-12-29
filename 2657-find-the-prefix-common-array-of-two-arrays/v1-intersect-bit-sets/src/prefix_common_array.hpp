#pragma once

#include <bit>
#include <iterator>
#include <vector>

class PrefixCommonArray {
public:
    std::vector<int> findThePrefixCommonArray(const std::vector<int>& A, const std::vector<int>& B) {
        std::vector<int> out(A.size());
        long long a = 0, b = 0;
        for (int i = 0; i < std::ssize(A); ++i) {
            a |= 1LL << A[i];
            b |= 1LL << B[i];
            out[i] = std::popcount(static_cast<unsigned long long>(a & b));
        }
        return out;
    }
};
