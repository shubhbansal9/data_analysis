// API Base URL
export const API_BASE_URL = 'http://localhost:5000/api';

// Account Types
export const ACCOUNT_TYPES = ['Savings', 'Current', 'FD', 'RD'];

// Loan Types
export const LOAN_TYPES = ['Personal Loan', 'Car Loan', 'Home Loan', 'Education Loan', 'Business Loan'];

// Card Types
export const CARD_TYPES = ['Credit Card', 'Debit Card', 'Petrol Credit Card', 'Movie Credit Card', 'Regular Card'];

// Locations
export const LOCATIONS = ['T Nagar', 'OMR', 'Perungudi', 'ECR', 'Anna Nagar', 'Velachery', 'Adyar'];

// Mock data for standalone testing (comment out when integrating with backend)
export const MOCK_CUSTOMERS = [
  { cust_id: 1, customer_name: 'Rahul', phone_number: '9875654635', location: 'T Nagar' },
  { cust_id: 2, customer_name: 'Pavan', phone_number: '9672654635', location: 'OMR' },
  { cust_id: 3, customer_name: 'Ramu', phone_number: '8983654635', location: 'Perungudi' },
  { cust_id: 4, customer_name: 'Raju', phone_number: '9875654564', location: 'T Nagar' },
  { cust_id: 5, customer_name: 'Ravi', phone_number: '6875654635', location: 'ECR' }
];

export const MOCK_ACCOUNTS = [
  { cust_id: 1, account_id: '12545665', account_type: 'Savings', balance: 50000 },
  { cust_id: 1, account_id: '1245698', account_type: 'FD', balance: 80000 },
  { cust_id: 1, account_id: '65897526', account_type: 'RD', balance: 60000 },
  { cust_id: 3, account_id: '6963645', account_type: 'Savings', balance: 6000 },
  { cust_id: 5, account_id: '6396580', account_type: 'Savings', balance: 90000 }
];

export const MOCK_LOANS = [
  { cust_id: 2, loan_number: '69587', loan_type: 'Car Loan', amount: 900000 },
  { cust_id: 3, loan_number: '45697', loan_type: 'Personal Loan', amount: 80000 },
  { cust_id: 1, loan_number: '45668', loan_type: 'Home Loan', amount: 6000000 },
  { cust_id: 2, loan_number: '569874', loan_type: 'Personal Loan', amount: 200000 },
  { cust_id: 5, loan_number: '63698', loan_type: 'Home Loan', amount: 9000000 }
];

export const MOCK_CARDS = [
  { cust_id: 1, card_number: '1245365299745', card_type: 'Movie Credit Card', max_limit: 300000 },
  { cust_id: 2, card_number: '6961246989369', card_type: 'Petrol Credit Card', max_limit: 200000 },
  { cust_id: 2, card_number: '6968712909365', card_type: 'Regular Card', max_limit: 300000 },
  { cust_id: 3, card_number: '6981246974562', card_type: 'Petrol Credit Card', max_limit: 300000 },
  { cust_id: 4, card_number: '9856246989369', card_type: 'Regular Card', max_limit: 300000 }
];
