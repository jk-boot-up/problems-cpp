#include "../src/employee_importance.hpp"

#include <deque>
#include <vector>

#include "check.hpp"

static EmployeeImportance solution;

/* The employees live here, so nobody has to delete them; a deque never moves its elements. */
static std::deque<EmployeeImportance::Employee> staff;

static EmployeeImportance::Employee* employee(int id, int importance, const std::vector<int>& below) {
    return &staff.emplace_back(id, importance, below);
}

TEST(examples) {
    expectEqual(11, solution.getImportance({employee(1, 5, {2, 3}), employee(2, 3, {}), employee(3, 3, {})}, 1));
    expectEqual(-3, solution.getImportance({employee(1, 2, {5}), employee(5, -3, {})}, 5));
    expectEqual(10, solution.getImportance(
                        {employee(4, 4, {}), employee(1, 1, {2}), employee(3, 3, {4}), employee(2, 2, {3})}, 1));
}
