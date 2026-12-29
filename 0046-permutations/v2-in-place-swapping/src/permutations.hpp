#pragma once

#include <iterator>
#include <utility>
#include <vector>

class Permutations {
public:
    std::vector<std::vector<int>> permute(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        std::vector<int> a = nums;
        permute(a, 0, out);
        return out;
    }

private:
    void permute(std::vector<int>& a, int i, std::vector<std::vector<int>>& out) {
        if (i == std::ssize(a)) {
            std::vector<int> p(a.begin(), a.end());
            out.push_back(p);
            return;
        }
        for (int j = i; j < std::ssize(a); ++j) {
            swap(a, i, j);
            permute(a, i + 1, out);
            swap(a, i, j);
        }
    }

    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
