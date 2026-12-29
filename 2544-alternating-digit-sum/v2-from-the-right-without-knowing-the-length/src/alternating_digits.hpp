#pragma once

class AlternatingDigits {
public:
    int alternateDigitSum(int n) {
        int sum = 0;
        for (; n > 0; n /= 10) sum = n % 10 - sum;
        return sum;
    }
};
