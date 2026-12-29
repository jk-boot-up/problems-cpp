#pragma once

#include <queue>
#include <utility>
#include <vector>

class MinimumBagLimit {
public:
    int minimumSize(const std::vector<int>& nums, int maxOperations) {
        auto bagsOrder = [&](const std::vector<int>& a, const std::vector<int>& b) { return largest(b) > largest(a); };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(bagsOrder)> bags(bagsOrder);
        for (int x : nums) bags.push({x, 1});
        for (int k = 0; k < maxOperations; ++k) {
            std::vector<int> bag = bags.top();
            bags.pop();
            ++bag[1];
            bags.push(std::move(bag));
        }
        return largest(bags.top());
    }

private:
    int largest(const std::vector<int>& bag) { return (bag[0] - 1) / bag[1] + 1; }
};
