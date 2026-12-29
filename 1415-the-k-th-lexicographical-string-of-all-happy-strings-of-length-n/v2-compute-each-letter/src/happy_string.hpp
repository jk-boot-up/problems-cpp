#pragma once

#include <iterator>
#include <string>

class HappyString {
public:
    std::string getHappyString(int n, int k) {
        int block = 1 << (n - 1);
        --k;
        if (k >= 3 * block) return "";
        char last = static_cast<char>('a' + k / block);
        std::string out = std::string() += last;
        while (std::ssize(out) < n) {
            k %= block;
            block /= 2;
            char smaller = last == 'a' ? 'b' : 'a', larger = last == 'c' ? 'b' : 'c';
            last = k < block ? smaller : larger;
            out += last;
        }
        return out;
    }
};
