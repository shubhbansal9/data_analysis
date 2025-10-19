import React, { useState } from 'react';
import './Forms.css';
import { addLoan } from '../../services/api';
import { LOAN_TYPES } from '../../utils/constants';

const LoanForm = ({ customers, onSubmit, onCancel }) => {
  const [formData, setFormData] = useState({
    cust_id: '',
    loan_type: '',
    amount: '',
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
    if (!formData.loan_type) {
      newErrors.loan_type = 'Loan type is required';
    }
    if (!formData.amount) {
      newErrors.amount = 'Loan amount is required';
    } else if (parseFloat(formData.amount) <= 0) {
      newErrors.amount = 'Loan amount must be greater than 0';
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
      await addLoan({
        ...formData,
        amount: parseFloat(formData.amount),
      });
      onSubmit();
    } catch (error) {
      console.error('Error adding loan:', error);
      alert('Failed to add loan. Please try again.');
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
        <label htmlFor="loan_type">Loan Type *</label>
        <select
          id="loan_type"
          name="loan_type"
          value={formData.loan_type}
          onChange={handleChange}
        >
          <option value="">Select loan type</option>
          {LOAN_TYPES.map((type) => (
            <option key={type} value={type}>
              {type}
            </option>
          ))}
        </select>
        {errors.loan_type && <div className="error-message">{errors.loan_type}</div>}
      </div>

      <div className="form-group">
        <label htmlFor="amount">Loan Amount *</label>
        <input
          type="number"
          id="amount"
          name="amount"
          value={formData.amount}
          onChange={handleChange}
          placeholder="Enter loan amount"
          step="0.01"
          min="0"
        />
        {errors.amount && <div className="error-message">{errors.amount}</div>}
      </div>

      <div className="form-actions">
        <button type="button" className="btn btn-secondary" onClick={onCancel}>
          Cancel
        </button>
        <button type="submit" className="btn btn-primary" disabled={loading}>
          {loading ? 'Adding...' : 'Add Loan'}
        </button>
      </div>
    </form>
  );
};

export default LoanForm;