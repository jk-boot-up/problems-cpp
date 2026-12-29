#pragma once

#include <cstdlib>
#include <optional>
#include <string>

#include "my_hash_map.hpp"

class FractionToDecimal {
public:
    std::string fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        std::string sb;
        if ((numerator < 0) ^ (denominator < 0)) sb += '-';
        long long n = std::abs(static_cast<long long>(numerator)), d = std::abs(static_cast<long long>(denominator));
        sb += std::to_string(n / d);
        long long r = n % d;
        if (r == 0) return sb;
        sb += '.';
        MyHashMap<long long, int> seenAt;
        while (r != 0) {
            std::optional<int> at = seenAt.get(r);
            if (at.has_value()) {
                sb.insert(sb.begin() + *at, '(');
                sb += ')';
                break;
            }
            seenAt[r] = static_cast<int>(sb.size());
            r *= 10;
            sb += std::to_string(r / d);
            r %= d;
        }
        return sb;
    }
};
