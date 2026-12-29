#pragma once

#include <iterator>
#include <vector>

class SetMismatch {
public:
    std::vector<int> findErrorNums(const std::vector<int>& nums) {
        int n = std::ssize(nums), dup = -1, missing = -1;
        std::vector<int> count(n + 1);
        for (int x : nums) ++count[x];
        for (int v = 1; v <= n; ++v) {
            if (count[v] == 2) dup = v;
            if (count[v] == 0) missing = v;
        }
        return {dup, missing};
    }
};
