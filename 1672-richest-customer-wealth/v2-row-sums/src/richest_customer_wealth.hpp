#pragma once

#include <algorithm>
#include <vector>

class RichestCustomerWealth {
public:
    int maximumWealth(const std::vector<std::vector<int>>& accounts) {
        int best = 0;
        for (const std::vector<int>& customer : accounts) {
            int sum = 0;
            for (int money : customer) sum += money;
            best = std::max(best, sum);
        }
        return best;
    }
};
