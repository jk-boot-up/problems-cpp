#pragma once

class KBeauty {
public:
    int divisorSubstrings(int num, int k) {
        long long size = 1;
        while (k-- > 0) size *= 10;
        int beauty = 0;
        for (long long rest = num;; rest /= 10) {
            long long part = rest % size;
            if (part > 0 && num % part == 0) ++beauty;
            if (rest < size) return beauty;
        }
    }
};
