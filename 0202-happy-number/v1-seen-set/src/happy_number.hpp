#pragma once

#include "my_hash_set.hpp"

class HappyNumber {
    static int next(int x) {
        int sum = 0;
        while (x > 0) {
            int d = x % 10;
            sum += d * d;
            x /= 10;
        }
        return sum;
    }

public:
    bool isHappy(int n) {
        MyHashSet<int> seen;
        while (n != 1 && seen.insert(n)) {
            n = next(n);
        }
        return n == 1;
    }
};
