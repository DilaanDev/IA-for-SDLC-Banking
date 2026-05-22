import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE } from "../api.js";
import { setAuth } from "../auth.js";

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");

    try {
      const body = new URLSearchParams();
      body.append("username", username);
      body.append("password", password);

      const response = await fetch(`${API_BASE}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body
      });

      if (!response.ok) {
        const detail = await response.text();
        throw new Error(detail || "Credenciales invalidas");
      }

      const data = await response.json();
      setAuth(data.access_token, data.role);
      navigate(data.role === "ADMIN" ? "/admin/rules" : "/dashboard");
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>Ingreso</h1>
        <p>Use las credenciales entregadas por el administrador.</p>
        {error && <p className="error">{error}</p>}
        <form onSubmit={handleSubmit} className="form">
          <label>
            Usuario
            <input value={username} onChange={(e) => setUsername(e.target.value)} required />
          </label>
          <label>
            Contrasena
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </label>
          <button type="submit">Ingresar</button>
        </form>
      </div>
    </div>
  );
}
