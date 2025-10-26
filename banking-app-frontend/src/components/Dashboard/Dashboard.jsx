import React, { useState, useEffect } from "react";
import "./Dashboard.css";
import DashboardSection from "./DashboardSection";
import CustomerTable from "../Tables/CustomerTable";
import AccountTable from "../Tables/AccountTable";
import LoanTable from "../Tables/LoanTable";
import CardTable from "../Tables/CardTable";
import Modal from "../Modal/Modal";
import CustomerForm from "../Forms/CustomerForm.jsx";
import AccountForm from "../Forms/AccountForm.jsx";
import LoanForm from "../Forms/LoanForm";
import CardForm from "../Forms/CardForm";
import Analytics from '../Analytics/Analytics';


import {
  getCustomers,
  getAccounts,
  getLoans,
  getCards,
} from "../../services/api";

const Dashboard = () => {
  const [expandedSection, setExpandedSection] = useState(null);
  const [modalOpen, setModalOpen] = useState(false);
  const [modalType, setModalType] = useState("");
  const [customers, setCustomers] = useState([]);
  const [accounts, setAccounts] = useState([]);
  const [loans, setLoans] = useState([]);
  const [cards, setCards] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchAllData();
  }, []);

  const fetchAllData = async () => {
    setLoading(true);
    try {
      const [customersRes, accountsRes, loansRes, cardsRes] = await Promise.all(
        [getCustomers(), getAccounts(), getLoans(), getCards()]
      );
      setCustomers(customersRes.data);
      setAccounts(accountsRes.data);
      setLoans(loansRes.data);
      setCards(cardsRes.data);
    } catch (error) {
      console.error("Error fetching data:", error);
    }
    setLoading(false);
  };

  const toggleSection = (section) => {
    setExpandedSection(expandedSection === section ? null : section);
  };

  const openModal = (type) => {
    setModalType(type);
    setModalOpen(true);
  };

  const closeModal = () => {
    setModalOpen(false);
    setModalType("");
  };

  const handleFormSubmit = () => {
    fetchAllData();
    closeModal();
  };

  const renderModalContent = () => {
    switch (modalType) {
      case "customer":
        return (
          <CustomerForm onSubmit={handleFormSubmit} onCancel={closeModal} />
        );
      case "account":
        return (
          <AccountForm
            customers={customers}
            onSubmit={handleFormSubmit}
            onCancel={closeModal}
          />
        );
      case "loan":
        return (
          <LoanForm
            customers={customers}
            onSubmit={handleFormSubmit}
            onCancel={closeModal}
          />
        );
      case "card":
        return (
          <CardForm
            customers={customers}
            onSubmit={handleFormSubmit}
            onCancel={closeModal}
          />
        );
      default:
        return null;
    }
  };

  const getModalTitle = () => {
    switch (modalType) {
      case "customer":
        return "Add Customer";
      case "account":
        return "Add Account";
      case "loan":
        return "Add Loan";
      case "card":
        return "Add Card";
      default:
        return "";
    }
  };
  // const handleResetDatabase = async () => {
  //   if (
  //     window.confirm(
  //       "Are you sure you want to reset the database? This will delete all data!"
  //     )
  //   ) {
  //     try {
  //       const response = await axios.post(
  //         "http://localhost:5000/reset-database"
  //       );
  //       alert("Database reset successfully!");
  //       fetchAllData(); // Refresh the data
  //     } catch (error) {
  //       alert("Error resetting database: " + error.message);
  //     }
  //   }
  // };
  return (
    <div className="dashboard-container">
      <div className="dashboard-wrapper">
        <div className="dashboard-header">
          <div>
            <h2>Manager Dashboard</h2>
            <p>Manage customer information, accounts, loans, and cards</p>
          </div>
          
        </div>

        <div className="dashboard-sections">
          <DashboardSection
            title="Customer Details"
            icon="👤"
            isExpanded={expandedSection === "customers"}
            onToggle={() => toggleSection("customers")}
            onAdd={() => openModal("customer")}
            count={customers.length}
          >
            <CustomerTable customers={customers} />
          </DashboardSection>

          <DashboardSection
            title="Account Details"
            icon="💳"
            isExpanded={expandedSection === "accounts"}
            onToggle={() => toggleSection("accounts")}
            onAdd={() => openModal("account")}
            count={accounts.length}
          >
            <AccountTable accounts={accounts} customers={customers} />
          </DashboardSection>

          <DashboardSection
            title="Loan Details"
            icon="🏦"
            isExpanded={expandedSection === "loans"}
            onToggle={() => toggleSection("loans")}
            onAdd={() => openModal("loan")}
            count={loans.length}
          >
            <LoanTable loans={loans} customers={customers} />
          </DashboardSection>

          <DashboardSection
            title="Card Details"
            icon="💰"
            isExpanded={expandedSection === "cards"}
            onToggle={() => toggleSection("cards")}
            onAdd={() => openModal("card")}
            count={cards.length}
          >
            <CardTable cards={cards} customers={customers} />
          </DashboardSection>
        </div>
      </div>
      <Analytics 
  customers={customers}
  accounts={accounts}
  loans={loans}
  cards={cards}
/>
      <Modal isOpen={modalOpen} onClose={closeModal} title={getModalTitle()}>
        {renderModalContent()}
      </Modal>

      {loading && (
        <div className="loading-overlay">
          <div className="spinner"></div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
