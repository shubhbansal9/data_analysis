import React, { useState, useEffect } from 'react';
import './UserDashboard.css';
import axios from 'axios';

const UserDashboard = ({ user, onLogout }) => {
  const [accounts, setAccounts] = useState([]);
  const [loans, setLoans] = useState([]);
  const [cards, setCards] = useState([]);
  const [transactions, setTransactions] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUserData();
  }, [user.cust_id]);

  const fetchUserData = async () => {
    setLoading(true);
    try {
      const [accountsRes, loansRes, cardsRes, transactionsRes] = await Promise.all([
        axios.get('http://localhost:5000/api/accounts'),
        axios.get('http://localhost:5000/api/loans'),
        axios.get('http://localhost:5000/api/cards'),
        axios.get(`http://localhost:5000/api/transactions/${user.cust_id}`)
      ]);

      setAccounts(accountsRes.data.filter(a => a.cust_id === user.cust_id));
      setLoans(loansRes.data.filter(l => l.cust_id === user.cust_id));
      setCards(cardsRes.data.filter(c => c.cust_id === user.cust_id));
      setTransactions(transactionsRes.data);
    } catch (error) {
      console.error('Error fetching user data:', error);
    }
    setLoading(false);
  };

  const downloadStatement = async () => {
    try {
      const response = await axios.get(
        `http://localhost:5000/api/bank-statement/${user.cust_id}/download`,
        { responseType: 'blob' }
      );

      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `bank_statement_${user.cust_id}.txt`);
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      alert('Error downloading statement');
    }
  };

  const totalBalance = accounts.reduce((sum, acc) => sum + acc.balance, 0);
  const totalLoans = loans.reduce((sum, loan) => sum + loan.amount, 0);
  const availableCredit = cards.reduce((sum, card) => sum + (card.max_limit - card.used_limit), 0);

  if (loading) {
    return <div className="loading-screen">Loading...</div>;
  }

  return (
    <div className="user-dashboard">
      <header className="user-header">
        <div className="user-header-content">
          <div className="user-info">
            <div className="user-avatar">{user.customer_name[0]}</div>
            <div>
              <h2>Welcome, {user.customer_name}!</h2>
              <p>Customer ID: {user.cust_id}</p>
            </div>
          </div>
          <button className="logout-btn" onClick={onLogout}>
            Logout
          </button>
        </div>
      </header>

      <div className="summary-section">
        <div className="summary-card balance-card">
          <div className="summary-icon">💰</div>
          <div className="summary-info">
            <h3>₹{totalBalance.toLocaleString()}</h3>
            <p>Total Balance</p>
          </div>
        </div>

        <div className="summary-card loans-card">
          <div className="summary-icon">🏦</div>
          <div className="summary-info">
            <h3>₹{totalLoans.toLocaleString()}</h3>
            <p>Outstanding Loans</p>
          </div>
        </div>

        <div className="summary-card credit-card">
          <div className="summary-icon">💳</div>
          <div className="summary-info">
            <h3>₹{availableCredit.toLocaleString()}</h3>
            <p>Available Credit</p>
          </div>
        </div>
      </div>

      <div className="user-section">
        <div className="section-header">
          <h3>My Accounts ({accounts.length})</h3>
        </div>
        <div className="accounts-grid">
          {accounts.map(account => (
            <div key={account.account_id} className="account-card">
              <div className="account-header">
                <span className="account-type">{account.account_type}</span>
                <span className="account-id">#{account.account_id}</span>
              </div>
              <div className="account-balance">
                ₹{account.balance.toLocaleString()}
              </div>
            </div>
          ))}
        </div>
      </div>

      {loans.length > 0 && (
        <div className="user-section">
          <div className="section-header">
            <h3>My Loans ({loans.length})</h3>
          </div>
          <div className="loans-list">
            {loans.map(loan => (
              <div key={loan.loan_number} className="loan-item">
                <div className="loan-info">
                  <h4>{loan.loan_type}</h4>
                  <p>Loan #: {loan.loan_number}</p>
                </div>
                <div className="loan-amount">
                  <span className="amount">₹{loan.amount.toLocaleString()}</span>
                  <span className={`status ${loan.status.toLowerCase()}`}>
                    {loan.status}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {cards.length > 0 && (
        <div className="user-section">
          <div className="section-header">
            <h3>My Cards ({cards.length})</h3>
          </div>
          <div className="cards-grid">
            {cards.map(card => (
              <div key={card.card_number} className="card-item">
                <div className="card-type">{card.card_type}</div>
                <div className="card-number">•••• {card.card_number.slice(-4)}</div>
                <div className="card-limits">
                  <div>
                    <span className="label">Used:</span>
                    <span className="value">₹{card.used_limit.toLocaleString()}</span>
                  </div>
                  <div>
                    <span className="label">Available:</span>
                    <span className="value">₹{(card.max_limit - card.used_limit).toLocaleString()}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="user-section">
        <div className="section-header">
          <h3>Recent Transactions</h3>
          <button className="download-btn" onClick={downloadStatement}>
            📄 Download Statement
          </button>
        </div>
        <div className="transactions-list">
          {transactions.length === 0 ? (
            <p className="no-data">No transactions yet</p>
          ) : (
            transactions.slice(0, 10).map(trans => (
              <div key={trans.transaction_id} className="transaction-item">
                <div className="trans-icon">
                  {trans.transaction_type === 'Deposit' ? '📥' : '📤'}
                </div>
                <div className="trans-info">
                  <h4>{trans.description}</h4>
                  <p>{new Date(trans.transaction_date).toLocaleDateString()}</p>
                </div>
                <div className={`trans-amount ${trans.transaction_type.toLowerCase()}`}>
                  {trans.transaction_type === 'Deposit' ? '+' : '-'}
                  ₹{trans.amount.toLocaleString()}
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
};

export default UserDashboard;