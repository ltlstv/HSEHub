#pragma once
#include <winsock2.h>
#include <string>

class Peer {
public:
    SOCKET sock;
    sockaddr_in addr;
    std::string ip;
    int port;

    Peer();
    bool connectToPeer(const std::string& ip, int port);
    bool waitForConnection(int port);
    void sendMessage(const std::string& data);
    std::string receiveMessage();
    void close();
};
