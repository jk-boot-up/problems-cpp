#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SubsetsII {
public:
    std::vector<std::vector<int>> subsetsWithDup(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(a, 0, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& a, int start, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        out.push_back(path);
        for (int i = start; i < std::ssize(a); ++i) {
            if (i > start && a[i] == a[i - 1]) continue;
            path.push_back(a[i]);
            backtrack(a, i + 1, path, out);
            path.pop_back();
        }
    }
};
