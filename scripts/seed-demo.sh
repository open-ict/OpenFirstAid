#!/bin/bash
curl -X POST http://localhost:8000/api/devices/register \
  -H "Content-Type: application/json" \
  -d '{"device_id":"OFA-DEMO-001","location":"Santorini Demo Site","description":"Pilot emergency node"}'

curl -X POST http://localhost:8000/api/events \
  -H "Content-Type: application/json" \
  -d '{"device_id":"OFA-DEMO-001","event_type":"panic_button","status":"ALERT","notes":"Demo trigger"}'
