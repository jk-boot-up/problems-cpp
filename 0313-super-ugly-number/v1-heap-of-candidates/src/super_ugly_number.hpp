#pragma once

#include <functional>
#include <queue>
#include <vector>

class SuperUglyNumber {
public:
    int nthSuperUglyNumber(int n, const std::vector<int>& primes) {
        std::priority_queue<long long, std::vector<long long>, std::greater<>> heap;
        heap.push(1);
        while (true) {
            long long smallest = heap.top();
            while (!heap.empty() && heap.top() == smallest) heap.pop();
            if (--n == 0) return static_cast<int>(smallest);
            for (int prime : primes) heap.push(smallest * prime);
        }
    }
};
