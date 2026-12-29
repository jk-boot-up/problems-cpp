#pragma once

#include <algorithm>
#include <string>
#include <vector>

class ValidateIPAddress {
public:
    std::string validIPAddress(const std::string& queryIP) {
        std::vector<std::string> v4 = parts(queryIP, '.'), v6 = parts(queryIP, ':');
        if (v4.size() == 4 && std::all_of(v4.begin(), v4.end(), isV4Part)) return "IPv4";
        if (v6.size() == 8 && std::all_of(v6.begin(), v6.end(), isV6Part)) return "IPv6";
        return "Neither";
    }

private:
    /** Splits at every separator and keeps empty parts, because "1.2.3." must be rejected. */
    static std::vector<std::string> parts(const std::string& s, char separator) {
        std::vector<std::string> out(1);
        for (char c : s) {
            if (c == separator) out.emplace_back();
            else out.back() += c;
        }
        return out;
    }

    static bool isV4Part(const std::string& p) {
        if (p.empty() || p.size() > 3 || (p.size() > 1 && p[0] == '0')) return false;
        int value = 0;
        for (char c : p) {
            if (c < '0' || c > '9') return false;
            value = value * 10 + c - '0';
        }
        return value <= 255;
    }

    static bool isV6Part(const std::string& p) {
        if (p.empty() || p.size() > 4) return false;
        for (char c : p) {
            bool hex = (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F');
            if (!hex) return false;
        }
        return true;
    }
};
