export default function Header({ token }) {
  return (
    <header className="header">
      <h1>OpenFirstAid Cloud</h1>
      <p>Emergency readiness dashboard</p>
      <small>{token ? "Authenticated session active" : "Demo mode"}</small>
    </header>
  );
}
