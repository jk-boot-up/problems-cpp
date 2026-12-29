#pragma once

#include <iterator>
#include <vector>

class StudentsUnableToEat {
public:
    int countStudents(const std::vector<int>& students, const std::vector<int>& sandwiches) {
        std::vector<int> want(2);
        for (int s : students) ++want[s];
        for (int i = 0; i < std::ssize(sandwiches); ++i) {
            if (want[sandwiches[i]] == 0) return std::ssize(sandwiches) - i;
            --want[sandwiches[i]];
        }
        return 0;
    }
};
