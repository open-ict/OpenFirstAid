import { useEffect, useState } from "react";
import { fetchDevices, fetchEvents } from "../api";
import Header from "../components/Header";
import StatCard from "../components/StatCard";
import EventTable from "../components/EventTable";

export default function Dashboard({ token }) {
  const [devices, setDevices] = useState([]);
  const [events, setEvents] = useState([]);

  useEffect(() => {
    fetchDevices().then(setDevices).catch(console.error);
    fetchEvents().then(setEvents).catch(console.error);
  }, []);

  return (
    <div className="container">
      <Header token={token} />
      <div className="grid">
        <StatCard title="Registered Devices" value={devices.length} />
        <StatCard title="Emergency Events" value={events.length} />
      </div>
      <EventTable events={events} />
    </div>
  );
}
