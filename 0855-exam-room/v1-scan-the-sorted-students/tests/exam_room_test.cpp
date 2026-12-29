#include "../src/exam_room.hpp"

#include "check.hpp"

TEST(examples) {
    ExamRoom r(10);
    expectEqual(0, r.seat());
    expectEqual(9, r.seat());
    expectEqual(4, r.seat());
    expectEqual(2, r.seat());
    r.leave(4);
    expectEqual(5, r.seat());
    ExamRoom q(4);
    expectEqual(0, q.seat());
    expectEqual(3, q.seat());
    expectEqual(1, q.seat());
    expectEqual(2, q.seat());
    q.leave(1);
    q.leave(3);
    expectEqual(1, q.seat());
}
