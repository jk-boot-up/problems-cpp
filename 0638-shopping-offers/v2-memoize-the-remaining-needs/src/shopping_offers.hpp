#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class ShoppingOffers {
    MyHashMap<std::vector<int>, int> memo;

public:
    int shoppingOffers(const std::vector<int>& price, const std::vector<std::vector<int>>& special,
                       const std::vector<int>& needs) {
        memo = {};
        return cheapest(price, special, needs);
    }

private:
    int cheapest(const std::vector<int>& price, const std::vector<std::vector<int>>& special,
                 const std::vector<int>& needs) {
        std::optional<int> known = memo.get(needs);
        if (known.has_value()) return *known;
        int best = 0, n = std::ssize(needs);
        for (int i = 0; i < n; ++i) best += needs[i] * price[i];
        for (const std::vector<int>& offer : special) {
            std::vector<int> rest;
            for (int i = 0; i < n && needs[i] >= offer[i]; ++i) rest.push_back(needs[i] - offer[i]);
            if (std::ssize(rest) == n) best = std::min(best, offer[n] + cheapest(price, special, rest));
        }
        memo[needs] = best;
        return best;
    }
};
