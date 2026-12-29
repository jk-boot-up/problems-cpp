#pragma once

#include <iterator>
#include <vector>

class ExamRoom {
    int n;
    std::vector<int> students;

public:
    explicit ExamRoom(int n) : n(n) {}

    int seat() {
        if (students.empty()) {
            students.push_back(0);
            return 0;
        }
        int best = students.front(), seat = 0, at = 0;
        for (int i = 1; i < std::ssize(students); ++i) {
            int d = (students[i] - students[i - 1]) / 2;
            if (d > best) {
                best = d;
                seat = students[i - 1] + d;
                at = i;
            }
        }
        if (n - 1 - students.back() > best) {
            seat = n - 1;
            at = std::ssize(students);
        }
        students.insert(students.begin() + at, seat);
        return seat;
    }

    void leave(int p) { std::erase(students, p); }
};
