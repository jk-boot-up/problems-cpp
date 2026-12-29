#pragma once

class SqrtX {
public:
    int mySqrt(int x) {
        long long r = x;
        while (r * r > x) {
            r = (r + x / r) / 2;
        }
        return static_cast<int>(r);
    }
};
