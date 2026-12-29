#pragma once

#include <string>
#include <vector>

class BaseballGame {
public:
    int calPoints(const std::vector<std::string>& operations) {
        std::vector<int> scores(operations.size());
        int size = 0, total = 0;
        for (const std::string& op : operations) {
            if (op == "C") {
                total -= scores[--size];
                continue;
            }
            if (op == "D") {
                scores[size] = 2 * scores[size - 1];
            } else if (op == "+") {
                scores[size] = scores[size - 1] + scores[size - 2];
            } else {
                scores[size] = std::stoi(op);
            }
            total += scores[size++];
        }
        return total;
    }
};
