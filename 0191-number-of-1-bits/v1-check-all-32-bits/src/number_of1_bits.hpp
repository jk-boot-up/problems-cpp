#pragma once

class NumberOf1Bits {
public:
    int hammingWeight(int n) {
        int count = 0;
        for (int i = 0; i < 32; ++i) count += static_cast<int>(static_cast<unsigned>(n) >> i) & 1;
        return count;
    }
};
