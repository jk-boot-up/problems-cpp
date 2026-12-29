#pragma once

class OneBitOperations {
public:
    int minimumOneBitOperations(int n) {
        int index = 0;
        for (; n > 0; n >>= 1) index ^= n;
        return index;
    }
};
