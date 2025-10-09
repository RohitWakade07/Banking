#include <iostream>
#include <mysql.h>

int main() {
    MYSQL* connection = mysql_init(nullptr);
    
    if (connection == nullptr) {
        std::cout << "MySQL initialization failed!" << std::endl;
        return 1;
    }
    
    std::cout << "MySQL client version: " << mysql_get_client_info() << std::endl;
    
    // Test connection (adjust credentials as needed)
    if (mysql_real_connect(connection, "127.0.0.1", "root", "root", nullptr, 3306, nullptr, 0)) {
        std::cout << "Successfully connected to MySQL!" << std::endl;
        mysql_close(connection);
    } else {
        std::cout << "Connection failed: " << mysql_error(connection) << std::endl;
        mysql_close(connection);
        return 1;
    }
    
    return 0;
}