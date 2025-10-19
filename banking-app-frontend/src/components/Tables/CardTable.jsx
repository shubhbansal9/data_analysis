import React from 'react';
import './Tables.css';

const CardTable = ({ cards, customers }) => {
  const getCustomerName = (custId) => {
    const customer = customers.find((c) => c.cust_id === custId);
    return customer ? customer.customer_name : 'Unknown';
  };

  if (!cards || cards.length === 0) {
    return (
      <div className="no-data">
        <div className="no-data-icon">💰</div>
        <p>No cards found</p>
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
            <th>Card Number</th>
            <th>Card Type</th>
            <th>Max Limit</th>
          </tr>
        </thead>
        <tbody>
          {cards.map((card, index) => (
            <tr key={`${card.card_number}-${index}`}>
              <td className="id-cell">{card.cust_id}</td>
              <td>{getCustomerName(card.cust_id)}</td>
              <td className="id-cell">{card.card_number}</td>
              <td>{card.card_type}</td>
              <td className="amount-cell">₹{card.max_limit.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default CardTable;