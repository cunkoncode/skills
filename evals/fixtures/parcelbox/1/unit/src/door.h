#pragma once

class Door {
public:
    explicit Door(int number);
    ~Door();
    void open();

private:
    int fd;
};
