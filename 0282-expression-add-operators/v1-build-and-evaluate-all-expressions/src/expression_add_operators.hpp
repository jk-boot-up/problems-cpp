#pragma once

#include <cctype>
#include <iterator>
#include <string>
#include <vector>

class ExpressionAddOperators {
public:
    std::vector<std::string> addOperators(const std::string& num, int target) {
        std::vector<std::string> out;
        std::string text = num.substr(0, 1);
        build(num, 1, text, target, out);
        return out;
    }

private:
    void build(const std::string& num, int i, std::string& text, int target, std::vector<std::string>& out) {
        if (i == std::ssize(num)) {
            if (hits(text, target)) out.push_back(text);
            return;
        }
        int length = std::ssize(text);
        for (const std::string& op : std::vector<std::string>{"", "+", "-", "*"}) {
            text += op;
            text += num[i];
            build(num, i + 1, text, target, out);
            text.resize(length);
        }
    }

    bool hits(const std::string& text, int target) {
        long long sum = 0, product = 1;
        char before = '+';
        for (int i = 0; i < std::ssize(text); ++i) {
            int start = i;
            long long number = 0;
            while (i < std::ssize(text) && std::isdigit(text[i])) number = 10 * number + text[i++] - '0';
            if (i - start > 1 && text[start] == '0') return false;
            if (before == '*') product *= number;
            else {
                if (start > 0) sum += product;
                product = before == '+' ? number : -number;
            }
            if (i < std::ssize(text)) before = text[i];
        }
        return sum + product == target;
    }
};
