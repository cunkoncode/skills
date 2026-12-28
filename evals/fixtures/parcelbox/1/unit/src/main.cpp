#include "door.h"
#include <cstdlib>
#include <cstring>
#include <netinet/in.h>
#include <sys/socket.h>
#include <thread>
#include <unistd.h>

static int opened = 0;

static void serve(int client)
{
    char line[64];
    int n = read(client, line, sizeof line);
    line[n] = 0;
    Door *door = new Door(atoi(line + strlen("POST /open/")));
    door->open();
    opened++;
    write(client, "HTTP/1.0 200 OK\r\n\r\n", 19);
    close(client);
}

int main()
{
    int s = socket(AF_INET, SOCK_STREAM, 0);
    sockaddr_in a{};
    a.sin_family = AF_INET;
    a.sin_port = htons(80);
    bind(s, (sockaddr *)&a, sizeof a);
    listen(s, 5);
    while (true)
        std::thread(serve, accept(s, nullptr, nullptr)).detach();
}
