#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PlusOne {
public:
    std::vector<int> plusOne(const std::vector<int>& digits) {
        std::vector<unsigned> number;  // base 2^32, lowest part first
        for (int d : digits) multiplyAdd(number, 10, d);
        multiplyAdd(number, 1, 1);
        std::vector<int> out;
        while (!number.empty()) out.push_back(divideBy10(number));
        std::reverse(out.begin(), out.end());
        return out;
    }

private:
    /** number = number * factor + carry */
    void multiplyAdd(std::vector<unsigned>& number, unsigned factor, unsigned long long carry) {
        for (unsigned& part : number) {
            carry += static_cast<unsigned long long>(part) * factor;
            part = static_cast<unsigned>(carry);
            carry >>= 32;
        }
        if (carry > 0) number.push_back(static_cast<unsigned>(carry));
    }

    /** number = number / 10; returns the remainder. */
    int divideBy10(std::vector<unsigned>& number) {
        unsigned long long rest = 0;
        for (int i = std::ssize(number) - 1; i >= 0; --i) {
            rest = rest << 32 | number[i];
            number[i] = static_cast<unsigned>(rest / 10);
            rest %= 10;
        }
        while (!number.empty() && number.back() == 0) number.pop_back();
        return static_cast<int>(rest);
    }
};
