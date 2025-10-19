import axios from 'axios';
import { 
  API_BASE_URL, 
  MOCK_CUSTOMERS, 
  MOCK_ACCOUNTS, 
  MOCK_LOANS, 
  MOCK_CARDS 
} from '../utils/constants';

// Toggle this to switch between mock data and real API
const USE_MOCK_DATA = false; // ⬅️ CHANGED TO FALSE

// API instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Mock data storage (in-memory for standalone testing)
let mockData = {
  customers: [...MOCK_CUSTOMERS],
  accounts: [...MOCK_ACCOUNTS],
  loans: [...MOCK_LOANS],
  cards: [...MOCK_CARDS],
};

// Helper function to simulate API delay
const delay = (ms) => new Promise(resolve => setTimeout(resolve, ms));

// ============= CUSTOMER APIS =============

export const getCustomers = async () => {
  if (USE_MOCK_DATA) {
    await delay(300);
    return { data: mockData.customers };
  }
  return await api.get('/customers'); // ⬅️ UNCOMMENTED
};

export const addCustomer = async (customerData) => {
  if (USE_MOCK_DATA) {
    await delay(300);
    const newCustomer = {
      ...customerData,
      cust_id: Math.max(...mockData.customers.map(c => c.cust_id), 0) + 1,
    };
    mockData.customers.push(newCustomer);
    return { data: newCustomer };
  }
  return await api.post('/customers', customerData); // ⬅️ UNCOMMENTED
};

// ============= ACCOUNT APIS =============

export const getAccounts = async () => {
  if (USE_MOCK_DATA) {
    await delay(300);
    return { data: mockData.accounts };
  }
  return await api.get('/accounts'); // ⬅️ UNCOMMENTED
};

export const addAccount = async (accountData) => {
  if (USE_MOCK_DATA) {
    await delay(300);
    const newAccount = {
      ...accountData,
      account_id: String(Math.floor(Math.random() * 100000000)),
    };
    mockData.accounts.push(newAccount);
    return { data: newAccount };
  }
  return await api.post('/accounts', accountData); // ⬅️ UNCOMMENTED
};

// ============= LOAN APIS =============

export const getLoans = async () => {
  if (USE_MOCK_DATA) {
    await delay(300);
    return { data: mockData.loans };
  }
  return await api.get('/loans'); // ⬅️ UNCOMMENTED
};

export const addLoan = async (loanData) => {
  if (USE_MOCK_DATA) {
    await delay(300);
    const newLoan = {
      ...loanData,
      loan_number: String(Math.floor(Math.random() * 100000)),
    };
    mockData.loans.push(newLoan);
    return { data: newLoan };
  }
  return await api.post('/loans', loanData); // ⬅️ UNCOMMENTED
};

// ============= CARD APIS =============

export const getCards = async () => {
  if (USE_MOCK_DATA) {
    await delay(300);
    return { data: mockData.cards };
  }
  return await api.get('/cards'); // ⬅️ UNCOMMENTED
};

export const addCard = async (cardData) => {
  if (USE_MOCK_DATA) {
    await delay(300);
    const newCard = {
      ...cardData,
    };
    mockData.cards.push(newCard);
    return { data: newCard };
  }
  return await api.post('/cards', cardData); // ⬅️ UNCOMMENTED
};

export default api;