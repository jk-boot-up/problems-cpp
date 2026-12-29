#pragma once

#include <iterator>
#include <string>

class HappyPrefix {
public:
    std::string longestPrefix(const std::string& s) {
        const long long mod = 1'000'000'007, base = 131;
        long long prefix = 0, suffix = 0, power = 1;
        int n = std::ssize(s), best = 0;
        for (int length = 1; length < n; ++length) {
            prefix = (prefix * base + s[length - 1]) % mod;
            suffix = (suffix + s[n - length] * power) % mod;
            power = power * base % mod;
            if (prefix == suffix && s.compare(0, length, s, n - length, length) == 0) best = length;
        }
        return s.substr(0, best);
    }
};
