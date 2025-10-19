import React from 'react';
import './Tables.css';

const LoanTable = ({ loans, customers }) => {
  const getCustomerName = (custId) => {
    const customer = customers.find((c) => c.cust_id === custId);
    return customer ? customer.customer_name : 'Unknown';
  };

  if (!loans || loans.length === 0) {
    return (
      <div className="no-data">
        <div className="no-data-icon">🏦</div>
        <p>No loans found</p>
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
            <th>Loan Number</th>
            <th>Loan Type</th>
            <th>Amount</th>
          </tr>
        </thead>
        <tbody>
          {loans.map((loan, index) => (
            <tr key={`${loan.loan_number}-${index}`}>
              <td className="id-cell">{loan.cust_id}</td>
              <td>{getCustomerName(loan.cust_id)}</td>
              <td className="id-cell">{loan.loan_number}</td>
              <td>{loan.loan_type}</td>
              <td className="amount-cell">₹{loan.amount.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default LoanTable;