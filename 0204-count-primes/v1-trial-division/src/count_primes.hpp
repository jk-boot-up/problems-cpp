#pragma once

class CountPrimes {
public:
    int countPrimes(int n) {
        int count = 0;
        for (int x = 2; x < n; ++x)
            if (isPrime(x)) ++count;
        return count;
    }

private:
    bool isPrime(int x) {
        for (int d = 2; static_cast<long long>(d) * d <= x; ++d)
            if (x % d == 0) return false;
        return true;
    }
};
