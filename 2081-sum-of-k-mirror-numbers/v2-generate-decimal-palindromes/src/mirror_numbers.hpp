#pragma once

class MirrorNumbers {
public:
    long long kMirror(int k, int n) {
        long long sum = 0;
        for (long long from = 1;; from *= 10) {
            for (int odd = 1; odd >= 0; --odd) {
                for (long long half = from; half < 10 * from; ++half) {
                    long long number = half;
                    for (long long rest = odd == 1 ? half / 10 : half; rest > 0; rest /= 10)
                        number = 10 * number + rest % 10;
                    if (!isMirror(number, k)) continue;
                    sum += number;
                    if (--n == 0) return sum;
                }
            }
        }
    }

private:
    bool isMirror(long long number, int base) {
        long long reversed = 0;
        for (long long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
};
