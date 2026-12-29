#pragma once

class ReduceIntegerToZero {
public:
    int minOperations(int n) {
        int operations = 0;
        while (n > 0) {
            if (n % 2 == 0) {
                n /= 2;
                continue;
            }
            n += n % 4 == 3 ? 1 : -1;
            ++operations;
        }
        return operations;
    }
};
