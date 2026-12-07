CREATE DATABASE IF NOT EXISTS securenet;
USE securenet;
CREATE TABLE IF NOT EXISTS events (
 id BIGINT AUTO_INCREMENT PRIMARY KEY, event_time DATETIME NOT NULL,
 hostname VARCHAR(255), username VARCHAR(255), source_ip VARCHAR(45) NOT NULL,
 source_port INT, event_type VARCHAR(64) NOT NULL, raw_log TEXT,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS alerts (
 id BIGINT AUTO_INCREMENT PRIMARY KEY, source_ip VARCHAR(45) NOT NULL,
 failed_attempts INT NOT NULL, first_seen DATETIME, last_seen DATETIME,
 description TEXT, likelihood INT, impact INT, risk_score INT,
 risk_level VARCHAR(20), created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
