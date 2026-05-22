import { useEffect, useState } from "react";
import { apiFetch } from "../api.js";
import TopBar from "../components/TopBar.jsx";

export default function AdminRules() {
  const [rules, setRules] = useState([]);
  const [message, setMessage] = useState("");
  const [uploadMessage, setUploadMessage] = useState("");
  const [segmentationMessage, setSegmentationMessage] = useState("");

  const loadRules = async () => {
    const response = await apiFetch("/rules");
    const data = await response.json();
    setRules(data);
  };

  useEffect(() => {
    loadRules().catch((err) => setMessage(err.message));
  }, []);

  const updateRule = async (rule) => {
    setMessage("");
    try {
      const response = await apiFetch(`/rules/${rule.segment}`, {
        method: "PUT",
        body: JSON.stringify({
          min_avg_balance: Number(rule.min_avg_balance),
          min_txn_count_30d: Number(rule.min_txn_count_30d)
        })
      });
      const updated = await response.json();
      setRules((prev) => prev.map((item) => (item.id === updated.id ? updated : item)));
      setMessage("Regla actualizada.");
    } catch (err) {
      setMessage(err.message);
    }
  };

  const handleFileUpload = async (path, file) => {
    if (!file) return;
    setUploadMessage("");
    try {
      const formData = new FormData();
      formData.append("file", file);
      const response = await apiFetch(path, { method: "POST", body: formData });
      const data = await response.json();
      setUploadMessage(`Carga completada. Registros creados: ${data.created}`);
    } catch (err) {
      setUploadMessage(err.message);
    }
  };

  const runSegmentation = async () => {
    setSegmentationMessage("");
    try {
      const response = await apiFetch("/segmentation/run", { method: "POST" });
      const data = await response.json();
      setSegmentationMessage(
        `Segmentacion ejecutada. Procesados: ${data.processed}, Actualizados: ${data.updated}`
      );
    } catch (err) {
      setSegmentationMessage(err.message);
    }
  };

  return (
    <div className="page">
      <TopBar title="Motor de Reglas" />
      <section className="card">
        <h2>Reglas de segmentacion</h2>
        {message && <p className="info">{message}</p>}
        <table>
          <thead>
            <tr>
              <th>Nivel</th>
              <th>Balance Promedio (3m)</th>
              <th>Transacciones 30d</th>
              <th>Accion</th>
            </tr>
          </thead>
          <tbody>
            {rules.map((rule) => (
              <tr key={rule.id}>
                <td>{rule.segment}</td>
                <td>
                  <input
                    type="number"
                    value={rule.min_avg_balance}
                    onChange={(e) =>
                      setRules((prev) =>
                        prev.map((item) =>
                          item.id === rule.id ? { ...item, min_avg_balance: e.target.value } : item
                        )
                      )
                    }
                  />
                </td>
                <td>
                  <input
                    type="number"
                    value={rule.min_txn_count_30d}
                    onChange={(e) =>
                      setRules((prev) =>
                        prev.map((item) =>
                          item.id === rule.id ? { ...item, min_txn_count_30d: e.target.value } : item
                        )
                      )
                    }
                  />
                </td>
                <td>
                  <button className="secondary" onClick={() => updateRule(rule)}>
                    Guardar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section className="card">
        <h2>Segmentacion automatica</h2>
        {segmentationMessage && <p className="info">{segmentationMessage}</p>}
        <button onClick={runSegmentation}>Ejecutar segmentacion</button>
      </section>

      <section className="card">
        <h2>Importacion CSV</h2>
        {uploadMessage && <p className="info">{uploadMessage}</p>}
        <div className="grid">
          <div>
            <p>Clientes (full_name,email,phone,branch_code,current_balance,avg_balance_3m)</p>
            <input
              type="file"
              accept=".csv"
              onChange={(e) => handleFileUpload("/imports/customers", e.target.files[0])}
            />
          </div>
          <div>
            <p>Transacciones (customer_id,amount,txn_date,txn_type)</p>
            <input
              type="file"
              accept=".csv"
              onChange={(e) => handleFileUpload("/imports/transactions", e.target.files[0])}
            />
          </div>
        </div>
      </section>
    </div>
  );
}
