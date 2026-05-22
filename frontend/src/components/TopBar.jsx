import { useNavigate } from "react-router-dom";
import { clearAuth, getRole } from "../auth.js";

export default function TopBar({ title }) {
  const navigate = useNavigate();
  const role = getRole();

  const logout = () => {
    clearAuth();
    navigate("/login");
  };

  return (
    <header className="topbar">
      <div>
        <h1>{title}</h1>
        <p className="subtitle">Rol activo: {role || "N/A"}</p>
      </div>
      <button className="secondary" onClick={logout}>
        Cerrar sesion
      </button>
    </header>
  );
}
