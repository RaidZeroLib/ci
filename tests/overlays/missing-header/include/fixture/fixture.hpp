#pragma once

// detail.hpp is outside include/fixture/, so it is not packaged in the template. The library still builds, but a
// project that applies the template cannot find it. The check in build-template must catch this.
#include "detail.hpp"

namespace fixture {
int answer();
}
