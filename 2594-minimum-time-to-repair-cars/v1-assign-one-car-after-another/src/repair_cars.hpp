#pragma once

#include <queue>
#include <utility>
#include <vector>

class RepairCars {
public:
    long long repairCars(const std::vector<int>& ranks, int cars) {
        // time, rank, cars
        auto nextOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(nextOrder)> next(
            nextOrder);
        for (int r : ranks) next.push({r, r, 1});
        long long time = 0;
        for (int i = 0; i < cars; ++i) {
            std::vector<long long> m = next.top();
            next.pop();
            time = m[0];
            ++m[2];
            m[0] = m[1] * m[2] * m[2];
            next.push(std::move(m));
        }
        return time;
    }
};
