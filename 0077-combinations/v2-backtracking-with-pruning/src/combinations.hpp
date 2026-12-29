#pragma once

#include <iterator>
#include <vector>

class Combinations {
public:
    std::vector<std::vector<int>> combine(int n, int k) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(n, k, 1, path, out);
        return out;
    }

private:
    void backtrack(int n, int k, int start, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == k) {
            out.push_back(path);
            return;
        }
        for (int i = start; i <= n - (k - std::ssize(path)) + 1; ++i) {
            path.push_back(i);
            backtrack(n, k, i + 1, path, out);
            path.pop_back();
        }
    }
};
