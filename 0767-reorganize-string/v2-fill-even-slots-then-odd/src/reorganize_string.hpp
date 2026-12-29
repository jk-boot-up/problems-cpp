#pragma once

#include <iterator>
#include <string>
#include <vector>

class ReorganizeString {
public:
    std::string reorganizeString(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        int top = 0;
        for (int c = 1; c < 26; ++c)
            if (count[c] > count[top]) top = c;
        if (count[top] > (n + 1) / 2) return "";
        std::string out(n, '\0');
        int pos = 0;
        for (int k = 0; k < 26; ++k) {
            int c = k == 0 ? top : (k == top ? 0 : k);
            for (; count[c] > 0; --count[c]) {
                if (pos >= n) pos = 1;
                out[pos] = static_cast<char>('a' + c);
                pos += 2;
            }
        }
        return out;
    }
};
