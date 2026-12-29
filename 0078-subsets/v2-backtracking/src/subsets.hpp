#pragma once

#include <iterator>
#include <vector>

class Subsets {
public:
    std::vector<std::vector<int>> subsets(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(nums, 0, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& nums, int start, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        out.push_back(path);
        for (int i = start; i < std::ssize(nums); ++i) {
            path.push_back(nums[i]);
            backtrack(nums, i + 1, path, out);
            path.pop_back();
        }
    }
};
