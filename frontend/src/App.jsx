import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { getRole, isAuthenticated } from "./auth.js";
import Login from "./pages/Login.jsx";
import AdminRules from "./pages/AdminRules.jsx";
import Dashboard from "./pages/Dashboard.jsx";

const ProtectedRoute = ({ roles, children }) => {
  if (!isAuthenticated()) {
    return <Navigate to="/login" replace />;
  }
  if (roles && !roles.includes(getRole())) {
    return <Navigate to="/login" replace />;
  }
  return children;
};

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route
          path="/admin/rules"
          element={
            <ProtectedRoute roles={["ADMIN"]}>
              <AdminRules />
            </ProtectedRoute>
          }
        />
        <Route
          path="/dashboard"
          element={
            <ProtectedRoute roles={["MANAGER", "ADMIN"]}>
              <Dashboard />
            </ProtectedRoute>
          }
        />
        <Route path="/" element={<Navigate to="/login" replace />} />
      </Routes>
    </BrowserRouter>
  );
}
