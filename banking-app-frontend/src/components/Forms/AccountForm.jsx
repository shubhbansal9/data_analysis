import React, { useState } from 'react';
import './Forms.css';
import { addAccount } from '../../services/api';
import { ACCOUNT_TYPES } from '../../utils/constants';

const AccountForm = ({ customers, onSubmit, onCancel }) => {
  const [formData, setFormData] = useState({
    cust_id: '',
    account_type: '',
    balance: '',
  });
  const [loading, setLoading] = useState(false);
  const [errors, setErrors] = useState({});

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: name === 'cust_id' ? parseInt(value) : value,
    }));
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: '' }));
    }
  };

  const validate = () => {
    const newErrors = {};
    if (!formData.cust_id) {
      newErrors.cust_id = 'Please select a customer';
    }
    if (!formData.account_type) {
      newErrors.account_type = 'Account type is required';
    }
    if (!formData.balance) {
      newErrors.balance = 'Balance is required';
    } else if (parseFloat(formData.balance) < 0) {
      newErrors.balance = 'Balance cannot be negative';
    }
    return newErrors;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const newErrors = validate();
    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    setLoading(true);
    try {
      await addAccount({
        ...formData,
        balance: parseFloat(formData.balance),
      });
      onSubmit();
    } catch (error) {
      console.error('Error adding account:', error);
      alert('Failed to add account. Please try again.');
    }
    setLoading(false);
  };

  return (
    <form className="form-container" onSubmit={handleSubmit}>
      <div className="form-group">
        <label htmlFor="cust_id">Select Customer *</label>
        <select
          id="cust_id"
          name="cust_id"
          value={formData.cust_id}
          onChange={handleChange}
        >
          <option value="">Choose a customer</option>
          {customers.map((customer) => (
            <option key={customer.cust_id} value={customer.cust_id}>
              {customer.customer_name} (ID: {customer.cust_id})
            </option>
          ))}
        </select>
        {errors.cust_id && <div className="error-message">{errors.cust_id}</div>}
      </div>

      <div className="form-group">
        <label htmlFor="account_type">Account Type *</label>
        <select
          id="account_type"
          name="account_type"
          value={formData.account_type}
          onChange={handleChange}
        >
          <option value="">Select account type</option>
          {ACCOUNT_TYPES.map((type) => (
            <option key={type} value={type}>
              {type}
            </option>
          ))}
        </select>
        {errors.account_type && <div className="error-message">{errors.account_type}</div>}
      </div>

      <div className="form-group">
        <label htmlFor="balance">Balance *</label>
        <input
          type="number"
          id="balance"
          name="balance"
          value={formData.balance}
          onChange={handleChange}
          placeholder="Enter initial balance"
          step="0.01"
          min="0"
        />
        {errors.balance && <div className="error-message">{errors.balance}</div>}
      </div>

      <div className="form-actions">
        <button type="button" className="btn btn-secondary" onClick={onCancel}>
          Cancel
        </button>
        <button type="submit" className="btn btn-primary" disabled={loading}>
          {loading ? 'Adding...' : 'Add Account'}
        </button>
      </div>
    </form>
  );
};

export default AccountForm;