#pragma once

#include <algorithm>
#include <vector>

class OrdersInBacklog {
public:
    int getNumberOfBacklogOrders(const std::vector<std::vector<int>>& orders) {
        std::vector<std::vector<int>> backlog;
        for (std::vector<int> o : orders) {
            int sign = o[2] == 0 ? 1 : -1;  // for sellers, compare the other way round
            while (o[1] > 0) {
                auto best = backlog.end();
                for (auto b = backlog.begin(); b != backlog.end(); ++b) {
                    if ((*b)[2] == o[2] || sign * (o[0] - (*b)[0]) < 0) continue;
                    if (best == backlog.end() || sign * ((*best)[0] - (*b)[0]) > 0) best = b;
                }
                if (best == backlog.end()) break;
                int traded = std::min(o[1], (*best)[1]);
                o[1] -= traded;
                (*best)[1] -= traded;
                if ((*best)[1] == 0) backlog.erase(best);
            }
            if (o[1] > 0) backlog.push_back(o);
        }
        long long total = 0;
        for (const std::vector<int>& o : backlog) total += o[1];
        return static_cast<int>(total % 1'000'000'007);
    }
};
