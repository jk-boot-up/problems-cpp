#pragma once

#include <iterator>
#include <string>

class ReverseWords {
public:
    std::string reverseWords(const std::string& s) {
        std::string sb;
        int i = std::ssize(s) - 1;
        while (i >= 0) {
            while (i >= 0 && s[i] == ' ') {
                --i;
            }
            if (i < 0) {
                break;
            }
            int end = i;
            while (i >= 0 && s[i] != ' ') {
                --i;
            }
            if (!sb.empty()) {
                sb += ' ';
            }
            sb.append(s, i + 1, end - i);
        }
        return sb;
    }
};
