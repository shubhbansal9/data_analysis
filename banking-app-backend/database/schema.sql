-- Banking Application Database Schema

-- Create database
CREATE DATABASE IF NOT EXISTS banking_app;
USE banking_app;

-- Drop tables if they exist (for clean setup)
DROP TABLE IF EXISTS cards;
DROP TABLE IF EXISTS loans;
DROP TABLE IF EXISTS accounts;
DROP TABLE IF EXISTS customers;

-- Customers table
CREATE TABLE customers (
    cust_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    location VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_customer_name (customer_name),
    INDEX idx_phone (phone_number)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Accounts table
CREATE TABLE accounts (
    account_id VARCHAR(50) PRIMARY KEY,
    cust_id INT NOT NULL,
    account_type VARCHAR(20) NOT NULL,
    balance DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cust_id) REFERENCES customers(cust_id) ON DELETE CASCADE,
    INDEX idx_cust_id (cust_id),
    INDEX idx_account_type (account_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Loans table
CREATE TABLE loans (
    loan_number VARCHAR(50) PRIMARY KEY,
    cust_id INT NOT NULL,
    loan_type VARCHAR(50) NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cust_id) REFERENCES customers(cust_id) ON DELETE CASCADE,
    INDEX idx_cust_id (cust_id),
    INDEX idx_loan_type (loan_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Cards table
CREATE TABLE cards (
    card_number VARCHAR(20) PRIMARY KEY,
    cust_id INT NOT NULL,
    card_type VARCHAR(50) NOT NULL,
    max_limit DECIMAL(15, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cust_id) REFERENCES customers(cust_id) ON DELETE CASCADE,
    INDEX idx_cust_id (cust_id),
    INDEX idx_card_type (card_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert sample data
INSERT INTO customers (customer_name, phone_number, location) VALUES
('Rahul', '9875654635', 'T Nagar'),
('Pavan', '9672654635', 'OMR'),
('Ramu', '8983654635', 'Perungudi'),
('Raju', '9875654564', 'T Nagar'),
('Ravi', '6875654635', 'ECR');

INSERT INTO accounts (account_id, cust_id, account_type, balance) VALUES
('12545665', 1, 'Savings', 50000.00),
('1245698', 1, 'FD', 80000.00),
('65897526', 1, 'RD', 60000.00),
('6963645', 3, 'Savings', 6000.00),
('6396580', 5, 'Savings', 90000.00);

INSERT INTO loans (loan_number, cust_id, loan_type, amount) VALUES
('69587', 2, 'Car Loan', 900000.00),
('45697', 3, 'Personal Loan', 80000.00),
('45668', 1, 'Home Loan', 6000000.00),
('569874', 2, 'Personal Loan', 200000.00),
('63698', 5, 'Home Loan', 9000000.00);

INSERT INTO cards (card_number, cust_id, card_type, max_limit) VALUES
('1245365299745', 1, 'Movie Credit Card', 300000.00),
('6961246989369', 2, 'Petrol Credit Card', 200000.00),
('6968712909365', 2, 'Regular Card', 300000.00),
('6981246974562', 3, 'Petrol Credit Card', 300000.00),
('9856246989369', 4, 'Regular Card', 300000.00);

SELECT 'Database setup completed successfully!' AS status;