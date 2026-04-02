import { useState } from "react";
import Dashboard from "./pages/Dashboard";
import Login from "./pages/Login";

export default function App() {
  const [token, setToken] = useState(localStorage.getItem("ofa_token") || "");

  function handleLogin(nextToken) {
    localStorage.setItem("ofa_token", nextToken);
    setToken(nextToken);
  }

  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  return <Dashboard token={token} />;
}
