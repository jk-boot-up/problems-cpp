#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class RestoreIPAddresses {
public:
    std::vector<std::string> restoreIpAddresses(const std::string& s) {
        std::vector<std::string> out;
        int n = std::ssize(s);
        for (int a = 1; a <= 3; ++a) {
            for (int b = a + 1; b <= a + 3; ++b) {
                for (int c = b + 1; c <= b + 3 && c < n; ++c) {
                    std::vector<std::string> parts{s.substr(0, a), s.substr(a, b - a), s.substr(b, c - b), s.substr(c)};
                    if (std::all_of(parts.begin(), parts.end(), valid)) {
                        out.push_back(parts[0] + "." + parts[1] + "." + parts[2] + "." + parts[3]);
                    }
                }
            }
        }
        return out;
    }

private:
    static bool valid(const std::string& part) {
        if (part.size() > 3 || (part.size() > 1 && part[0] == '0')) return false;
        return std::stoi(part) <= 255;
    }
};
