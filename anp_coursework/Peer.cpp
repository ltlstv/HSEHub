#define _WINSOCK_DEPRECATED_NO_WARNINGS
#include "Peer.h"
#include <iostream>


Peer::Peer() {
    sock = socket(AF_INET, SOCK_STREAM, 0);
    port = 12345;
}

bool Peer::connectToPeer(const std::string& ip, int port) {
    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);
    addr.sin_addr.s_addr = inet_addr(ip.c_str());

    return connect(sock, (sockaddr*)&addr, sizeof(addr)) != SOCKET_ERROR;
}

bool Peer::waitForConnection(int port) {
    SOCKET listenSock = socket(AF_INET, SOCK_STREAM, 0);
    sockaddr_in servAddr{};
    servAddr.sin_family = AF_INET;
    servAddr.sin_port = htons(port);
    servAddr.sin_addr.s_addr = INADDR_ANY;

    bind(listenSock, (sockaddr*)&servAddr, sizeof(servAddr));
    listen(listenSock, 1);
    int len = sizeof(addr);
    sock = accept(listenSock, (sockaddr*)&addr, &len);
    closesocket(listenSock);

    return sock != INVALID_SOCKET;
}

void Peer::sendMessage(const std::string& data) {
    int len = data.length();
    send(sock, (char*)&len, sizeof(len), 0);
    send(sock, data.c_str(), len, 0);
}

std::string Peer::receiveMessage() {
    int len = 0;
    recv(sock, (char*)&len, sizeof(len), 0);
    char* buffer = new char[len + 1];
    recv(sock, buffer, len, 0);
    buffer[len] = '\0';
    std::string result(buffer);
    delete[] buffer;
    return result;
}

void Peer::close() {
    closesocket(sock);
}
