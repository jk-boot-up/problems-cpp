#pragma once

#include <iterator>
#include <vector>

class CombinationSumIII {
public:
    std::vector<std::vector<int>> combinationSum3(int k, int n) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        dfs(1, k, n, path, out);
        return out;
    }

private:
    void dfs(int start, int k, int left, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == k) {
            if (left == 0) out.push_back(path);
            return;
        }
        for (int d = start; d <= 9 && d <= left; ++d) {
            path.push_back(d);
            dfs(d + 1, k, left - d, path, out);
            path.pop_back();
        }
    }
};
