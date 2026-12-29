#pragma once

class CountGoodStrings {
    int low = 0;
    int high = 0;
    int zero = 0;
    int one = 0;

public:
    int countGoodStrings(int low, int high, int zero, int one) {
        this->low = low;
        this->high = high;
        this->zero = zero;
        this->one = one;
        return static_cast<int>(count(0) % 1'000'000'007);
    }

private:
    long long count(int length) {
        if (length > high) return 0;
        return (length >= low ? 1 : 0) + count(length + zero) + count(length + one);
    }
};
