#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ShoppingOffers {
public:
    int shoppingOffers(const std::vector<int>& price, const std::vector<std::vector<int>>& special,
                       const std::vector<int>& needs) {
        return buy(price, special, needs, 0);
    }

private:
    int buy(const std::vector<int>& price, const std::vector<std::vector<int>>& special, const std::vector<int>& needs,
            int from) {
        int best = 0, n = std::ssize(needs);
        for (int i = 0; i < n; ++i) best += needs[i] * price[i];
        for (int k = from; k < std::ssize(special); ++k) {
            const std::vector<int>& offer = special[k];
            std::vector<int> rest;
            for (int i = 0; i < n; ++i) rest.push_back(needs[i] - offer[i]);
            if ((*std::min_element(rest.begin(), rest.end())) >= 0)
                best = std::min(best, offer[n] + buy(price, special, rest, k));
        }
        return best;
    }
};
