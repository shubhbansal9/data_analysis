import React, { useState } from 'react';
import './Forms.css';
import { addCard } from '../../services/api';
import { CARD_TYPES } from '../../utils/constants';

const CardForm = ({ customers, onSubmit, onCancel }) => {
  const [formData, setFormData] = useState({
    cust_id: '',
    card_number: '',
    card_type: '',
    max_limit: '',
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
    if (!formData.card_number.trim()) {
      newErrors.card_number = 'Card number is required';
    } else if (!/^\d{13,16}$/.test(formData.card_number)) {
      newErrors.card_number = 'Card number must be 13-16 digits';
    }
    if (!formData.card_type) {
      newErrors.card_type = 'Card type is required';
    }
    if (!formData.max_limit) {
      newErrors.max_limit = 'Maximum limit is required';
    } else if (parseFloat(formData.max_limit) <= 0) {
      newErrors.max_limit = 'Maximum limit must be greater than 0';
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
      await addCard({
        ...formData,
        max_limit: parseFloat(formData.max_limit),
      });
      onSubmit();
    } catch (error) {
      console.error('Error adding card:', error);
      alert('Failed to add card. Please try again.');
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
        <label htmlFor="card_number">Card Number *</label>
        <input
          type="text"
          id="card_number"
          name="card_number"
          value={formData.card_number}
          onChange={handleChange}
          placeholder="Enter 13-16 digit card number"
          maxLength="16"
        />
        {errors.card_number && <div className="error-message">{errors.card_number}</div>}
      </div>

      <div className="form-group">
        <label htmlFor="card_type">Card Type *</label>
        <select
          id="card_type"
          name="card_type"
          value={formData.card_type}
          onChange={handleChange}
        >
          <option value="">Select card type</option>
          {CARD_TYPES.map((type) => (
            <option key={type} value={type}>
              {type}
            </option>
          ))}
        </select>
        {errors.card_type && <div className="error-message">{errors.card_type}</div>}
      </div>

      <div className="form-group">
        <label htmlFor="max_limit">Maximum Limit *</label>
        <input
          type="number"
          id="max_limit"
          name="max_limit"
          value={formData.max_limit}
          onChange={handleChange}
          placeholder="Enter maximum credit limit"
          step="0.01"
          min="0"
        />
        {errors.max_limit && <div className="error-message">{errors.max_limit}</div>}
      </div>

      <div className="form-actions">
        <button type="button" className="btn btn-secondary" onClick={onCancel}>
          Cancel
        </button>
        <button type="submit" className="btn btn-primary" disabled={loading}>
          {loading ? 'Adding...' : 'Add Card'}
        </button>
      </div>
    </form>
  );
};

export default CardForm;