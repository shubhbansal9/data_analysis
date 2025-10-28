import React, { useState, useEffect, useMemo, useCallback } from "react";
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
import Analytics from "../Analytics/Analytics";
import { FaSearch } from "react-icons/fa";

import {
  getCustomers,
  getAccounts,
  getLoans,
  getCards,
  deleteCustomer,
  deleteAccount,
  deleteLoan,
  deleteCard,
} from "../../services/api";

// -----------------------------
// SearchBar Component
// -----------------------------
const SearchBar = React.memo(({ section, placeholder, value, onChange, onClear }) => (
  <div className="search-bar-container">
    <div className="search-input-wrapper">
      <FaSearch className="search-icon" />
      <input
        type="text"
        placeholder={placeholder}
        value={value}
        onChange={onChange}
        className="search-input"
      />
      {value && (
        <button onClick={onClear} className="clear-search-btn" title="Clear search">
          ✕
        </button>
      )}
    </div>
  </div>
));

// -----------------------------
// No Results Message
// -----------------------------
const NoResultsMessage = React.memo(({ section, onClear }) => (
  <div className="no-results-message">
    <div className="no-results-icon">🔍</div>
    <h3>No results found</h3>
    <p>No {section} match your search criteria</p>
    <div className="no-results-actions">
      <button onClick={onClear} className="clear-filters-btn">
        Clear Search
      </button>
    </div>
  </div>
));

// -----------------------------
// Delete Confirmation Modal
// -----------------------------
const DeleteConfirmationModal = ({ isOpen, onClose, onConfirm, itemType, itemName }) => {
  if (!isOpen) return null;
  return (
    <div className="delete-modal-overlay" onClick={onClose}>
      <div className="delete-modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="delete-modal-header">
          <div className="delete-modal-icon">⚠️</div>
          <h3>Confirm Deletion</h3>
        </div>
        <div className="delete-modal-body">
          <p>Are you sure you want to delete this {itemType}?</p>
          {itemName && <p className="delete-item-name"><strong>{itemName}</strong></p>}
          <p className="delete-warning">This action cannot be undone.</p>
        </div>
        <div className="delete-modal-footer">
          <button className="cancel-delete-btn" onClick={onClose}>Cancel</button>
          <button className="confirm-delete-btn" onClick={onConfirm}>Delete</button>
        </div>
      </div>
    </div>
  );
};

// -----------------------------
// Main Dashboard Component
// -----------------------------
const Dashboard = () => {
  const [expandedSection, setExpandedSection] = useState(null);
  const [modalOpen, setModalOpen] = useState(false);
  const [modalType, setModalType] = useState("");
  const [customers, setCustomers] = useState([]);
  const [accounts, setAccounts] = useState([]);
  const [loans, setLoans] = useState([]);
  const [cards, setCards] = useState([]);
  const [loading, setLoading] = useState(false);

  const [deleteModal, setDeleteModal] = useState({ isOpen: false, type: "", id: null, name: "" });
  const [searchQueries, setSearchQueries] = useState({ customers: "", accounts: "", loans: "", cards: "" });
  const [showExportMenu, setShowExportMenu] = useState(null);

  useEffect(() => { fetchAllData(); }, []);

  const fetchAllData = async () => {
    setLoading(true);
    try {
      const [customersRes, accountsRes, loansRes, cardsRes] = await Promise.all([
        getCustomers(), getAccounts(), getLoans(), getCards()
      ]);
      setCustomers(customersRes.data);
      setAccounts(accountsRes.data);
      setLoans(loansRes.data);
      setCards(cardsRes.data);
    } catch (error) {
      console.error("Error fetching data:", error);
    }
    setLoading(false);
  };

  // -----------------------------
  // Delete Handlers
  // -----------------------------
  const handleDeleteClick = useCallback((type, id, name) => {
    setDeleteModal({ isOpen: true, type, id, name });
  }, []);

  const handleDeleteConfirm = async () => {
    const { type, id } = deleteModal;
    setLoading(true);
    try {
      switch (type) {
        case "customer": await deleteCustomer(id); break;
        case "account": await deleteAccount(id); break;
        case "loan": await deleteLoan(id); break;
        case "card": await deleteCard(id); break;
        default: break;
      }
      await fetchAllData();
      setDeleteModal({ isOpen: false, type: "", id: null, name: "" });
    } catch (error) {
      console.error("Error deleting item:", error);
      alert(`Failed to delete ${type}. Please try again.`);
    }
    setLoading(false);
  };

  const handleDeleteCancel = useCallback(() => {
    setDeleteModal({ isOpen: false, type: "", id: null, name: "" });
  }, []);

  // -----------------------------
  // Search Logic
  // -----------------------------
  const searchData = useCallback((data, section, query) => {
    if (!query) return data;
    const lowerQuery = query.toLowerCase();
    switch (section) {
      case "customers":
        return data.filter(
          (item) =>
            String(item.customer_name || "").toLowerCase().includes(lowerQuery) ||
            String(item.phone_number || "").toLowerCase().includes(lowerQuery) ||
            String(item.location || "").toLowerCase().includes(lowerQuery) ||
            String(item.cust_id || "").toLowerCase().includes(lowerQuery)
        );
      case "accounts":
        return data.filter(
          (item) =>
            String(item.account_id || "").toLowerCase().includes(lowerQuery) ||
            String(item.cust_id || "").toLowerCase().includes(lowerQuery)
        );
      case "loans":
        return data.filter(
          (item) =>
            String(item.loan_number || "").toLowerCase().includes(lowerQuery) ||
            String(item.cust_name || "").toLowerCase().includes(lowerQuery)
        );
      case "cards":
        return data.filter(
          (item) =>
            String(item.card_number || "").toLowerCase().includes(lowerQuery) ||
            String(item.cust_name || "").toLowerCase().includes(lowerQuery)
        );
      default:
        return data;
    }
  }, []);

  const filteredCustomers = useMemo(() => searchData(customers, "customers", searchQueries.customers), [customers, searchQueries.customers, searchData]);
  const filteredAccounts = useMemo(() => searchData(accounts, "accounts", searchQueries.accounts), [accounts, searchQueries.accounts, searchData]);
  const filteredLoans = useMemo(() => searchData(loans, "loans", searchQueries.loans), [loans, searchQueries.loans, searchData]);
  const filteredCards = useMemo(() => searchData(cards, "cards", searchQueries.cards), [cards, searchQueries.cards, searchData]);

  const handleSearchChange = useCallback((section, value) => {
    setSearchQueries((prev) => ({ ...prev, [section]: value }));
  }, []);
  const clearSearch = useCallback((section) => {
    setSearchQueries((prev) => ({ ...prev, [section]: "" }));
  }, []);

  // -----------------------------
  // Export Functionality
  // -----------------------------
  const exportToCSV = (data, filename) => {
    if (!data || data.length === 0) return alert("No data to export");
    const headers = Object.keys(data[0]);
    const csvContent = [
      headers.join(","),
      ...data.map((row) => headers.map((h) => `"${String(row[h] || "")}"`).join(","))
    ].join("\n");
    const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = `${filename}_${new Date().toISOString().split("T")[0]}.csv`;
    link.click();
  };

  const exportToJSON = (data, filename) => {
    if (!data || data.length === 0) return alert("No data to export");
    const jsonContent = JSON.stringify(data, null, 2);
    const blob = new Blob([jsonContent], { type: "application/json" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = `${filename}_${new Date().toISOString().split("T")[0]}.json`;
    link.click();
  };

  const handleExport = (section, format) => {
    let data, filename;
    switch (section) {
      case "customers": data = filteredCustomers; filename = "customers"; break;
      case "accounts": data = filteredAccounts; filename = "accounts"; break;
      case "loans": data = filteredLoans; filename = "loans"; break;
      case "cards": data = filteredCards; filename = "cards"; break;
      default: return;
    }
    format === "csv" ? exportToCSV(data, filename) : exportToJSON(data, filename);
    setShowExportMenu(null);
  };

  // -----------------------------
  // Modal + UI handlers
  // -----------------------------
  const toggleSection = (section) => setExpandedSection(expandedSection === section ? null : section);
  const openModal = (type) => { setModalType(type); setModalOpen(true); };
  const closeModal = () => { setModalOpen(false); setModalType(""); };
  const handleFormSubmit = () => { fetchAllData(); closeModal(); };

  const renderModalContent = () => {
    switch (modalType) {
      case "customer": return <CustomerForm onSubmit={handleFormSubmit} onCancel={closeModal} />;
      case "account": return <AccountForm customers={customers} onSubmit={handleFormSubmit} onCancel={closeModal} />;
      case "loan": return <LoanForm customers={customers} onSubmit={handleFormSubmit} onCancel={closeModal} />;
      case "card": return <CardForm customers={customers} onSubmit={handleFormSubmit} onCancel={closeModal} />;
      default: return null;
    }
  };

  const getModalTitle = () => ({
    customer: "Add Customer",
    account: "Add Account",
    loan: "Add Loan",
    card: "Add Card"
  }[modalType] || "");

  // -----------------------------
  // Render
  // -----------------------------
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
          {/* Customers Section */}
          <DashboardSection
            title="Customer Details"
            icon="👤"
            isExpanded={expandedSection === "customers"}
            onToggle={() => toggleSection("customers")}
            onAdd={() => openModal("customer")}
            count={customers.length}
          >
            <div className="section-toolbar">
              <SearchBar
                section="customers"
                placeholder="Search customers by name, phone, or location..."
                value={searchQueries.customers}
                onChange={(e) => handleSearchChange("customers", e.target.value)}
                onClear={() => clearSearch("customers")}
              />
              <div className="export-dropdown">
                <button
                  onClick={() =>
                    setShowExportMenu(showExportMenu === "customers" ? null : "customers")
                  }
                  className="toolbar-btn"
                >
                  📥 Export
                </button>
                {showExportMenu === "customers" && (
                  <div className="export-menu">
                    <button onClick={() => handleExport("customers", "csv")}>📊 CSV</button>
                    <button onClick={() => handleExport("customers", "json")}>📄 JSON</button>
                  </div>
                )}
              </div>
            </div>
            {filteredCustomers.length > 0 ? (
              <CustomerTable customers={filteredCustomers} onDelete={(id, name) => handleDeleteClick("customer", id, name)} />
            ) : (
              <NoResultsMessage section="customers" onClear={() => clearSearch("customers")} />
            )}
          </DashboardSection>

          {/* Accounts Section */}
          <DashboardSection
            title="Account Details"
            icon="💳"
            isExpanded={expandedSection === "accounts"}
            onToggle={() => toggleSection("accounts")}
            onAdd={() => openModal("account")}
            count={accounts.length}
          >
            <div className="section-toolbar">
              <SearchBar
                section="accounts"
                placeholder="Search accounts by name, number, or type..."
                value={searchQueries.accounts}
                onChange={(e) => handleSearchChange("accounts", e.target.value)}
                onClear={() => clearSearch("accounts")}
              />
              <div className="export-dropdown">
                <button
                  onClick={() =>
                    setShowExportMenu(showExportMenu === "accounts" ? null : "accounts")
                  }
                  className="toolbar-btn"
                >
                  📥 Export
                </button>
                {showExportMenu === "accounts" && (
                  <div className="export-menu">
                    <button onClick={() => handleExport("accounts", "csv")}>📊 CSV</button>
                    <button onClick={() => handleExport("accounts", "json")}>📄 JSON</button>
                  </div>
                )}
              </div>
            </div>
            <AccountTable
              accounts={filteredAccounts}
              customers={customers}
              onDelete={(id, name) => handleDeleteClick("account", id, name)}
            />
          </DashboardSection>

          {/* Loans Section */}
          <DashboardSection
            title="Loan Details"
            icon="🏦"
            isExpanded={expandedSection === "loans"}
            onToggle={() => toggleSection("loans")}
            onAdd={() => openModal("loan")}
            count={loans.length}
          >
            <div className="section-toolbar">
              <SearchBar
                section="loans"
                placeholder="Search loans by name, ID, or status..."
                value={searchQueries.loans}
                onChange={(e) => handleSearchChange("loans", e.target.value)}
                onClear={() => clearSearch("loans")}
              />
              <div className="export-dropdown">
                <button
                  onClick={() =>
                    setShowExportMenu(showExportMenu === "loans" ? null : "loans")
                  }
                  className="toolbar-btn"
                >
                  📥 Export
                </button>
                {showExportMenu === "loans" && (
                  <div className="export-menu">
                    <button onClick={() => handleExport("loans", "csv")}>📊 CSV</button>
                    <button onClick={() => handleExport("loans", "json")}>📄 JSON</button>
                  </div>
                )}
              </div>
            </div>
            <LoanTable loans={filteredLoans} customers={customers} onDelete={(id, name) => handleDeleteClick("loan", id, name)} />
          </DashboardSection>

          {/* Cards Section */}
          <DashboardSection
            title="Card Details"
            icon="💰"
            isExpanded={expandedSection === "cards"}
            onToggle={() => toggleSection("cards")}
            onAdd={() => openModal("card")}
            count={cards.length}
          >
            <div className="section-toolbar">
              <SearchBar
                section="cards"
                placeholder="Search cards by name, number, or type..."
                value={searchQueries.cards}
                onChange={(e) => handleSearchChange("cards", e.target.value)}
                onClear={() => clearSearch("cards")}
              />
              <div className="export-dropdown">
                <button
                  onClick={() =>
                    setShowExportMenu(showExportMenu === "cards" ? null : "cards")
                  }
                  className="toolbar-btn"
                >
                  📥 Export
                </button>
                {showExportMenu === "cards" && (
                  <div className="export-menu">
                    <button onClick={() => handleExport("cards", "csv")}>📊 CSV</button>
                    <button onClick={() => handleExport("cards", "json")}>📄 JSON</button>
                  </div>
                )}
              </div>
            </div>
            <CardTable cards={filteredCards} customers={customers} onDelete={(id, name) => handleDeleteClick("card", id, name)} />
          </DashboardSection>
        </div>
      </div>

      {/* Analytics Section */}
      <Analytics customers={customers} accounts={accounts} loans={loans} cards={cards} />

      {/* Add/Edit Modal */}
      <Modal isOpen={modalOpen} onClose={closeModal} title={getModalTitle()}>
        {renderModalContent()}
      </Modal>

      {/* Delete Confirmation Modal */}
      <DeleteConfirmationModal
        isOpen={deleteModal.isOpen}
        onClose={handleDeleteCancel}
        onConfirm={handleDeleteConfirm}
        itemType={deleteModal.type}
        itemName={deleteModal.name}
      />

      {/* Loading Overlay */}
      {loading && (
        <div className="loading-overlay">
          <div className="spinner"></div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
