#pragma once

#include <deque>
#include <iterator>
#include <vector>

class RestoreArrayFromPairs {
public:
    std::vector<int> restoreArray(const std::vector<std::vector<int>>& adjacentPairs) {
        std::deque<int> chain(adjacentPairs[0].begin(), adjacentPairs[0].end());
        std::vector<bool> used(adjacentPairs.size());
        used[0] = true;
        while (chain.size() <= adjacentPairs.size()) {
            for (int i = 1; i < std::ssize(adjacentPairs); ++i) {
                if (used[i]) continue;
                int a = adjacentPairs[i][0], b = adjacentPairs[i][1];
                used[i] = true;
                if (chain.front() == a) chain.push_front(b);
                else if (chain.front() == b) chain.push_front(a);
                else if (chain.back() == a) chain.push_back(b);
                else if (chain.back() == b) chain.push_back(a);
                else used[i] = false;
            }
        }
        return {chain.begin(), chain.end()};
    }
};
