#pragma once

#include <iterator>
#include <vector>

class Permutations {
public:
    std::vector<std::vector<int>> permute(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        std::vector<bool> used(nums.size());
        std::vector<int> path;
        backtrack(nums, used, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& nums, std::vector<bool>& used, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == std::ssize(nums)) {
            out.push_back(path);
            return;
        }
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (used[i]) continue;
            used[i] = true;
            path.push_back(nums[i]);
            backtrack(nums, used, path, out);
            path.pop_back();
            used[i] = false;
        }
    }
};
