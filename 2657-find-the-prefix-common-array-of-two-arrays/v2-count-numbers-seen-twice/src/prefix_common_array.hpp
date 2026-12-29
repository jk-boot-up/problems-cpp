#pragma once

#include <iterator>
#include <vector>

class PrefixCommonArray {
public:
    std::vector<int> findThePrefixCommonArray(const std::vector<int>& A, const std::vector<int>& B) {
        std::vector<bool> seen(A.size() + 1);
        std::vector<int> out(A.size());
        int common = 0;
        for (int i = 0; i < std::ssize(A); ++i) {
            for (int x : std::vector<int>{A[i], B[i]}) {
                if (seen[x]) ++common;
                seen[x] = true;
            }
            out[i] = common;
        }
        return out;
    }
};
