import React from 'react';
import './Tables.css';

const AccountTable = ({ accounts, customers }) => {
  const getCustomerName = (custId) => {
    const customer = customers.find((c) => c.cust_id === custId);
    return customer ? customer.customer_name : 'Unknown';
  };

  if (!accounts || accounts.length === 0) {
    return (
      <div className="no-data">
        <div className="no-data-icon">💳</div>
        <p>No accounts found</p>
      </div>
    );
  }

  return (
    <div className="table-wrapper">
      <table className="data-table">
        <thead>
          <tr>
            <th>Cust ID</th>
            <th>Customer Name</th>
            <th>Account ID</th>
            <th>Account Type</th>
            <th>Balance</th>
          </tr>
        </thead>
        <tbody>
          {accounts.map((account, index) => (
            <tr key={`${account.account_id}-${index}`}>
              <td className="id-cell">{account.cust_id}</td>
              <td>{getCustomerName(account.cust_id)}</td>
              <td className="id-cell">{account.account_id}</td>
              <td>{account.account_type}</td>
              <td className="amount-cell">₹{account.balance.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default AccountTable;