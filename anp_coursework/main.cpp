#include <iostream>
#include <winsock2.h>
#include <windows.h>
#include <wincrypt.h>
#include <fstream>
#include "Message.h"
#include "Peer.h"

#define _WINSOCK_DEPRECATED_NO_WARNINGS

#pragma comment(lib, "ws2_32.lib")
#pragma comment(lib, "advapi32.lib")

using namespace std;

void handleClient(Peer& peer);
void handleServer(Peer& peer);

void handleClient(Peer& peer) {
    std::string ip;
    std::cout << "Enter server IP: ";
    std::cin >> ip;
    std::cin.ignore();

    if (!peer.connectToPeer(ip, 12345)) {
        std::cerr << "Connection failed.\n";
        return;
    }

    std::string line;
    while (true) {
        std::cout << "[You] > ";
        std::getline(std::cin, line);
        if (line == "!exit") break;

        Message msg("text", line);
        peer.sendMessage("TEXT:" + msg.content + "|HASH:" + msg.sha256Hash);
        std::string reply = peer.receiveMessage();
        std::cout << "[Peer] " << reply << std::endl;
    }

    peer.close();
}

void handleServer(Peer& peer) {
    std::cout << "Waiting for incoming connection...\n";
    if (!peer.waitForConnection(12345)) {
        std::cerr << "Connection failed.\n";
        return;
    }

    while (true) {
        std::string data = peer.receiveMessage();
        if (data.empty()) break;

        std::cout << "[Client] " << data << std::endl;

        std::string reply;
        std::cout << "[You] > ";
        std::getline(std::cin, reply);
        if (reply == "!exit") break;

        Message msg("text", reply);
        peer.sendMessage("TEXT:" + msg.content + "|HASH:" + msg.sha256Hash);
    }

    peer.close();
}


int main() {
    WSADATA wsaData;
    WSAStartup(MAKEWORD(2, 2), &wsaData);

    cout << "Secure Chat CLI\nChoose mode: [1] Server | [2] Client\n> ";
    int mode;
    cin >> mode;
    cin.ignore();

    Peer peer;

    if (mode == 1) {
        handleServer(peer);
    }
    else {
        handleClient(peer);
    }

    WSACleanup();
    return 0;
}
