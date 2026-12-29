#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RichestCustomerWealth {
public:
    int maximumWealth(const std::vector<std::vector<int>>& accounts) {
        std::vector<int> wealth(accounts.size());
        for (int bank = 0; bank < std::ssize(accounts[0]); ++bank)
            for (int customer = 0; customer < std::ssize(accounts); ++customer)
                wealth[customer] += accounts[customer][bank];
        return *std::max_element(wealth.begin(), wealth.end());
    }
};
