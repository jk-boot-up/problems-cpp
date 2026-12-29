#pragma once

#include <iterator>
#include <vector>

class ProductOfNumbers {
    std::vector<int> numbers;

public:
    void add(int num) { numbers.push_back(num); }

    int getProduct(int k) {
        int product = 1;
        for (int i = std::ssize(numbers) - k; i < std::ssize(numbers); ++i) product *= numbers[i];
        return product;
    }
};
