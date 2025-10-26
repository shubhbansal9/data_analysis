import React from 'react';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import './Analytics.css';

const Analytics = ({ customers, accounts, loans, cards }) => {
  // Calculate statistics
  const totalBalance = accounts.reduce((sum, acc) => sum + acc.balance, 0);
  const totalLoans = loans.reduce((sum, loan) => sum + loan.amount, 0);
  const totalCreditLimit = cards.reduce((sum, card) => sum + card.max_limit, 0);

  // Account type distribution
  const accountTypes = accounts.reduce((acc, account) => {
    acc[account.account_type] = (acc[account.account_type] || 0) + 1;
    return acc;
  }, {});

  const accountChartData = Object.keys(accountTypes).map(type => ({
    name: type,
    value: accountTypes[type]
  }));

  // Loan type distribution
  const loanTypes = loans.reduce((acc, loan) => {
    acc[loan.loan_type] = (acc[loan.loan_type] || 0) + loan.amount;
    return acc;
  }, {});

  const loanChartData = Object.keys(loanTypes).map(type => ({
    name: type,
    amount: loanTypes[type]
  }));

  const COLORS = ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#43e97b'];

  return (
    <div className="analytics-container">
      <h2 className="analytics-title">Analytics Dashboard</h2>
      
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">👥</div>
          <div className="stat-info">
            <h3>{customers.length}</h3>
            <p>Total Customers</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">💰</div>
          <div className="stat-info">
            <h3>₹{(totalBalance / 1000000).toFixed(2)}M</h3>
            <p>Total Deposits</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">🏦</div>
          <div className="stat-info">
            <h3>₹{(totalLoans / 1000000).toFixed(2)}M</h3>
            <p>Total Loans</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">💳</div>
          <div className="stat-info">
            <h3>₹{(totalCreditLimit / 1000000).toFixed(2)}M</h3>
            <p>Credit Limit</p>
          </div>
        </div>
      </div>

      <div className="charts-grid">
        <div className="chart-card">
          <h3>Account Distribution</h3>
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie
                data={accountChartData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {accountChartData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <h3>Loans by Type</h3>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={loanChartData}>
              <XAxis dataKey="name" angle={-45} textAnchor="end" height={80} />
              <YAxis />
              <Tooltip formatter={(value) => `₹${(value / 1000000).toFixed(2)}M`} />
              <Bar dataKey="amount" fill="#667eea" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};

export default Analytics;