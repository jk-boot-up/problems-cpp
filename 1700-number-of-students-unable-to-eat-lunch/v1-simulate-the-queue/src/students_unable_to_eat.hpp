#pragma once

#include <iterator>
#include <queue>
#include <vector>

class StudentsUnableToEat {
public:
    int countStudents(const std::vector<int>& students, const std::vector<int>& sandwiches) {
        std::queue<int> queue;
        for (int s : students) queue.push(s);
        int top = 0, refused = 0;
        while (refused < std::ssize(queue)) {
            int student = queue.front();
            queue.pop();
            if (student == sandwiches[top]) {
                ++top;
                refused = 0;
            } else {
                queue.push(student);
                ++refused;
            }
        }
        return std::ssize(queue);
    }
};
