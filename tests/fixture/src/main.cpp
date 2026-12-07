#include "main.h"
#include "fixture/fixture.hpp"

void initialize() {}
void disabled() {}
void competition_initialize() {}
void autonomous() {}

void opcontrol() {
    while (true) {
        printf("%d\n", fixture::answer());
        pros::delay(1000);
    }
}
