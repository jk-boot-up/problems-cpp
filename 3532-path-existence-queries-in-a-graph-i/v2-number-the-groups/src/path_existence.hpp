#pragma once

#include <iterator>
#include <vector>

class PathExistence {
public:
    std::vector<bool> pathExistenceQueries(int n, const std::vector<int>& nums, int maxDiff,
                                           const std::vector<std::vector<int>>& queries) {
        std::vector<int> group(n);
        for (int i = 1; i < n; ++i) group[i] = group[i - 1] + (nums[i] - nums[i - 1] > maxDiff ? 1 : 0);
        std::vector<bool> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = group[queries[i][0]] == group[queries[i][1]];
        return out;
    }
};
