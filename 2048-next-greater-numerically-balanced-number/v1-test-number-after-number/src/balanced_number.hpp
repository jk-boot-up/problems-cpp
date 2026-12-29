#pragma once

#include <vector>

class BalancedNumber {
public:
    int nextBeautifulNumber(int n) {
        int x = n + 1;
        while (!isBalanced(x)) ++x;
        return x;
    }

private:
    bool isBalanced(int x) {
        std::vector<int> count(10);
        for (int rest = x; rest > 0; rest /= 10) ++count[rest % 10];
        if (count[0] > 0) return false;
        for (int d = 1; d < 10; ++d)
            if (count[d] > 0 && count[d] != d) return false;
        return true;
    }
};
