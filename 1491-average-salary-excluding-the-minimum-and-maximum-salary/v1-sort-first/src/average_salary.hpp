#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AverageSalary {
public:
    double average(std::vector<int> salary) {
        std::sort(salary.begin(), salary.end());
        double sum = 0;
        for (int i = 1; i < std::ssize(salary) - 1; ++i) sum += salary[i];
        return sum / (static_cast<int>(salary.size()) - 2);
    }
};
