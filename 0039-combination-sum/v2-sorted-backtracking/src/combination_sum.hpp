#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CombinationSum {
public:
    std::vector<std::vector<int>> combinationSum(const std::vector<int>& candidates, int target) {
        std::vector<int> c = candidates;
        std::sort(c.begin(), c.end());
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(c, 0, target, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& c, int start, int remaining, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        if (remaining == 0) {
            out.push_back(path);
            return;
        }
        for (int i = start; i < std::ssize(c) && c[i] <= remaining; ++i) {
            path.push_back(c[i]);
            backtrack(c, i, remaining - c[i], path, out);
            path.pop_back();
        }
    }
};
