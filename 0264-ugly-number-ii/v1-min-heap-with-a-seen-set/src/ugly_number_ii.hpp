#pragma once

#include <functional>
#include <queue>
#include <vector>

#include "my_hash_set.hpp"

class UglyNumberII {
public:
    int nthUglyNumber(int n) {
        std::priority_queue<long long, std::vector<long long>, std::greater<>> heap;
        MyHashSet<long long> queued;
        heap.push(1LL);
        queued.insert(1LL);
        long long x = 1;
        for (int k = 0; k < n; ++k) {
            x = heap.top();
            heap.pop();
            for (long long f : std::vector<long long>{2, 3, 5})
                if (queued.insert(x * f)) heap.push(x * f);
        }
        return static_cast<int>(x);
    }
};
