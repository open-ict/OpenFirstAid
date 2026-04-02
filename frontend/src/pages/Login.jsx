import { useState } from "react";
import { login } from "../api";

export default function Login({ onLogin }) {
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("demo123");
  const [error, setError] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    try {
      const data = await login(email, password);
      if (data.access_token) {
        onLogin(data.access_token);
      } else {
        setError("Login failed");
      }
    } catch (err) {
      setError("Login failed");
    }
  }

  return (
    <div className="container">
      <div className="card" style={{maxWidth: 420, margin: "40px auto"}}>
        <h2>Login</h2>
        <form onSubmit={handleSubmit}>
          <div style={{marginBottom: 12}}>
            <label>Email</label>
            <input value={email} onChange={(e) => setEmail(e.target.value)} style={{width: "100%", padding: 10, marginTop: 6}} />
          </div>
          <div style={{marginBottom: 12}}>
            <label>Password</label>
            <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} style={{width: "100%", padding: 10, marginTop: 6}} />
          </div>
          <button type="submit">Sign in</button>
          {error ? <p>{error}</p> : null}
        </form>
      </div>
    </div>
  );
}
