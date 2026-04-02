export default function EventTable({ events }) {
  return (
    <div className="card">
      <h3>Recent Events</h3>
      <table>
        <thead>
          <tr>
            <th>Device</th>
            <th>Type</th>
            <th>Status</th>
            <th>Notes</th>
          </tr>
        </thead>
        <tbody>
          {events.map((item) => (
            <tr key={item.id}>
              <td>{item.device_id}</td>
              <td>{item.event_type}</td>
              <td>{item.status}</td>
              <td>{item.notes || "-"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
