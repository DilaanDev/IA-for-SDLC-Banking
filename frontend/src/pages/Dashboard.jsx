import { useEffect, useState } from "react";
import { apiFetch } from "../api.js";
import TopBar from "../components/TopBar.jsx";
import StatCard from "../components/StatCard.jsx";

export default function Dashboard() {
  const [customers, setCustomers] = useState([]);
  const [summary, setSummary] = useState(null);
  const [segmentFilter, setSegmentFilter] = useState("");
  const [error, setError] = useState("");

  const loadData = async () => {
    const summaryResponse = await apiFetch("/dashboard/summary");
    const summaryData = await summaryResponse.json();
    setSummary(summaryData);

    const customersResponse = await apiFetch(
      segmentFilter ? `/dashboard/customers?segment=${segmentFilter}` : "/dashboard/customers"
    );
    const customerData = await customersResponse.json();
    setCustomers(customerData);
  };

  useEffect(() => {
    loadData().catch((err) => setError(err.message));
  }, [segmentFilter]);

  const downloadFile = async (path, filename) => {
    try {
      const response = await apiFetch(path);
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = filename;
      link.click();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="page">
      <TopBar title="Panel de Control" />
      {error && <p className="error">{error}</p>}

      <section className="stats">
        <StatCard label="Clientes" value={summary?.total_customers ?? 0} />
        <StatCard label="Balance Total" value={summary?.total_balance?.toFixed(2) ?? "0.00"} />
      </section>

      <section className="card">
        <div className="filters">
          <div>
            <label>
              Segmento
              <select value={segmentFilter} onChange={(e) => setSegmentFilter(e.target.value)}>
                <option value="">Todos</option>
                <option value="Platinum">Platinum</option>
                <option value="Gold">Gold</option>
                <option value="Silver">Silver</option>
              </select>
            </label>
          </div>
          <div className="actions">
            <button onClick={() => downloadFile("/export/csv", "segmentacion_clientes.csv")}>
              Exportar CSV
            </button>
            <button onClick={() => downloadFile("/export/pdf", "segmentacion_clientes.pdf")}>
              Exportar PDF
            </button>
          </div>
        </div>

        <table>
          <thead>
            <tr>
              <th>Cliente</th>
              <th>Email</th>
              <th>Sucursal</th>
              <th>Segmento</th>
              <th>Balance Prom</th>
              <th>Balance Actual</th>
              <th>Tx 30d</th>
            </tr>
          </thead>
          <tbody>
            {customers.map((customer) => (
              <tr key={customer.customer_id}>
                <td>{customer.full_name}</td>
                <td>{customer.email}</td>
                <td>{customer.branch_code}</td>
                <td>{customer.segment}</td>
                <td>{customer.avg_balance_3m.toFixed(2)}</td>
                <td>{customer.current_balance.toFixed(2)}</td>
                <td>{customer.txn_count_30d}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
}
