#include "door.h"
#include <fcntl.h>
#include <string>
#include <unistd.h>

Door::Door(int number)
{
    fd = ::open(("/dev/door" + std::to_string(number)).c_str(), O_WRONLY);
}

Door::~Door()
{
    close(fd);
}

void Door::open()
{
    write(fd, "1", 1);
}
