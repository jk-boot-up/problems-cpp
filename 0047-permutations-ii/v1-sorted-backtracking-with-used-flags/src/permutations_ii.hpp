#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PermutationsII {
public:
    std::vector<std::vector<int>> permuteUnique(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        std::vector<bool> used(a.size());
        std::vector<int> path;
        backtrack(a, used, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& a, std::vector<bool>& used, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == std::ssize(a)) {
            out.push_back(path);
            return;
        }
        for (int i = 0; i < std::ssize(a); ++i) {
            if (used[i] || (i > 0 && a[i] == a[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            path.push_back(a[i]);
            backtrack(a, used, path, out);
            path.pop_back();
            used[i] = false;
        }
    }
};
