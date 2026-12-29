#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CinemaSeats {
public:
    int maxNumberOfFamilies(int n, const std::vector<std::vector<int>>& reservedSeats) {
        std::vector<std::vector<int>> seats = reservedSeats;
        std::stable_sort(seats.begin(), seats.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int groups = 2 * n;
        for (int i = 0; i < std::ssize(seats);) {
            bool left = true, middle = true, right = true;
            for (int row = seats[i][0]; i < std::ssize(seats) && seats[i][0] == row; ++i) {
                int s = seats[i][1];
                if (s >= 2 && s <= 5) left = false;
                if (s >= 4 && s <= 7) middle = false;
                if (s >= 6 && s <= 9) right = false;
            }
            if (left && right) continue;
            groups -= left || right || middle ? 1 : 2;
        }
        return groups;
    }
};
