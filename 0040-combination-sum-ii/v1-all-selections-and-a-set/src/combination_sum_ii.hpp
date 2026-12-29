#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class CombinationSumII {
public:
    std::vector<std::vector<int>> combinationSum2(const std::vector<int>& candidates, int target) {
        std::vector<int> sorted = candidates;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::vector<int>> out;
        std::vector<int> chosen;
        MyHashSet<std::vector<int>> seen;
        choose(sorted, 0, target, chosen, seen, out);
        return out;
    }

private:
    void choose(const std::vector<int>& a, int i, int left, std::vector<int>& chosen, MyHashSet<std::vector<int>>& seen,
                std::vector<std::vector<int>>& out) {
        if (left == 0) {
            std::vector<int> copy = chosen;
            if (seen.insert(copy)) out.push_back(copy);
            return;
        }
        if (i == std::ssize(a) || left < 0) return;
        chosen.push_back(a[i]);
        choose(a, i + 1, left - a[i], chosen, seen, out);
        chosen.pop_back();
        choose(a, i + 1, left, chosen, seen, out);
    }
};
