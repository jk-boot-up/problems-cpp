#pragma once

class MirrorNumbers {
public:
    long long kMirror(int k, int n) {
        long long sum = 0;
        for (long long number = 1; n > 0; ++number) {
            if (!isMirror(number, 10) || !isMirror(number, k)) continue;
            sum += number;
            --n;
        }
        return sum;
    }

private:
    bool isMirror(long long number, int base) {
        long long reversed = 0;
        for (long long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
};
