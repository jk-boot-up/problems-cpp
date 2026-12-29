#pragma once

class RangeBitwiseAnd {
public:
    int rangeBitwiseAnd(int left, int right) {
        int out = left;
        for (long long x = left; x <= right && out != 0; ++x) out &= static_cast<int>(x);
        return out;
    }
};
