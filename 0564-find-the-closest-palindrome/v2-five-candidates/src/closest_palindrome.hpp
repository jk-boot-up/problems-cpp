#pragma once

#include <cstdlib>
#include <iterator>
#include <string>
#include <vector>

class ClosestPalindrome {
public:
    std::string nearestPalindromic(const std::string& n) {
        int d = std::ssize(n);
        long long number = std::stoll(n), prefix = std::stoll(n.substr(0, (d + 1) / 2));
        std::vector<long long> candidates = {power(d - 1) - 1, power(d) + 1, mirror(prefix - 1, d), mirror(prefix, d),
                                             mirror(prefix + 1, d)};
        long long best = -1;
        for (long long c : candidates) {
            if (c == number || c < 0) continue;
            long long now = std::abs(c - number), before = std::abs(best - number);
            if (best < 0 || now < before || (now == before && c < best)) best = c;
        }
        return std::to_string(best);
    }

private:
    long long mirror(long long prefix, int digits) {
        long long result = prefix;
        for (long long rest = digits % 2 == 0 ? prefix : prefix / 10; rest > 0; rest /= 10)
            result = 10 * result + rest % 10;
        return result;
    }

    long long power(int exponent) {
        long long p = 1;
        while (exponent-- > 0) p *= 10;
        return p;
    }
};
