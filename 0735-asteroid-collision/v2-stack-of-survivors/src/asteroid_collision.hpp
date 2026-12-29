#pragma once

#include <iterator>
#include <stack>
#include <vector>

class AsteroidCollision {
public:
    std::vector<int> asteroidCollision(const std::vector<int>& asteroids) {
        std::stack<int> stack;
        for (int a : asteroids) {
            bool alive = true;
            while (alive && a < 0 && !stack.empty() && stack.top() > 0) {
                int top = stack.top();
                if (top < -a) stack.pop();
                else {
                    alive = false;
                    if (top == -a) stack.pop();
                }
            }
            if (alive) stack.push(a);
        }
        std::vector<int> out(stack.size());
        for (int i = std::ssize(out) - 1; i >= 0; --i) {
            out[i] = stack.top();
            stack.pop();
        }
        return out;
    }
};
