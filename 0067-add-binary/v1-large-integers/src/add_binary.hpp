#pragma once

#include <algorithm>
#include <bitset>
#include <cstddef>
#include <iterator>
#include <string>
#include <utility>
#include <vector>

class AddBinary {
public:
    std::string addBinary(const std::string& a, const std::string& b) {
        std::vector<unsigned> x = parse(a), y = parse(b);
        if (x.size() < y.size()) std::swap(x, y);
        unsigned long long carry = 0;
        for (int i = 0; i < std::ssize(x); ++i) {
            carry += x[i];
            if (i < std::ssize(y)) carry += y[i];
            x[i] = static_cast<unsigned>(carry);
            carry >>= 32;
        }
        if (carry > 0) x.push_back(1);
        return toText(x);
    }

private:
    /** Groups of 32 bits, lowest group first. */
    std::vector<unsigned> parse(const std::string& text) {
        std::vector<unsigned> number;
        for (int end = std::ssize(text); end > 0; end -= 32) {
            int start = std::max(0, end - 32);
            number.push_back(static_cast<unsigned>(std::stoul(text.substr(start, end - start), nullptr, 2)));
        }
        return number;
    }

    std::string toText(const std::vector<unsigned>& number) {
        std::string out;
        for (int i = std::ssize(number) - 1; i >= 0; --i) out += std::bitset<32>(number[i]).to_string();
        std::size_t first = out.find('1');
        return first == std::string::npos ? "0" : out.substr(first);
    }
};
