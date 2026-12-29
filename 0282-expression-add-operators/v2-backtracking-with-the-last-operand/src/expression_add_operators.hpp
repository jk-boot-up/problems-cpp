#pragma once

#include <iterator>
#include <string>
#include <vector>

class ExpressionAddOperators {
public:
    std::vector<std::string> addOperators(const std::string& num, int target) {
        std::vector<std::string> out;
        dfs(num, target, 0, 0, 0, std::string(), out);
        return out;
    }

private:
    void dfs(const std::string& num, long long target, int pos, long long value, long long last, std::string expr,
             std::vector<std::string>& out) {
        if (pos == std::ssize(num)) {
            if (value == target) out.push_back(expr);
            return;
        }
        int len = std::ssize(expr);
        for (int i = pos; i < std::ssize(num); ++i) {
            if (i > pos && num[pos] == '0') break;
            long long cur = std::stoll(num.substr(pos, i + 1 - pos));
            if (pos == 0) {
                dfs(num, target, i + 1, cur, cur, expr += std::to_string(cur), out);
                expr.resize(len);
                continue;
            }
            dfs(num, target, i + 1, value + cur, cur, (expr += '+') += std::to_string(cur), out);
            expr.resize(len);
            dfs(num, target, i + 1, value - cur, -cur, (expr += '-') += std::to_string(cur), out);
            expr.resize(len);
            dfs(num, target, i + 1, value - last + last * cur, last * cur, (expr += '*') += std::to_string(cur), out);
            expr.resize(len);
        }
    }
};
