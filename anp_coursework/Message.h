#pragma once
#include <string>
#include <vector>

class Message {
public:
    std::string type; // "text" or "file"
    std::string content;
    std::string sha256Hash;

    Message(const std::string& type, const std::string& content);
    static std::string calculateSHA256(const std::string& data);
};
