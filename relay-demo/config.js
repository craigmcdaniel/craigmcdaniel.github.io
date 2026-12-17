'use strict';
// Simulation settings. The optional reader uses a separate server-side policy.
const CONFIG = {
  mode: 'simulation',
  zone: 'America/New_York',
  duration: 60,
  speed: 1,
  keep: 12,
  // Each adapter advertises [source, displayName, host, kind, signals].
  // Each signal is [key, label, unit, interval in ms (0 = irregular), baseline, amplitude].
  inventory: [
    [
      'infinity-net',
      'INFINITY network',
      'INFINITY',
      'network',
      [
        ['throughput', 'Network throughput', 'Mbps', 1000, 95, 75],
        ['packets', 'Packet rate', 'pps', 1000, 1710, 1260],
        ['flow', 'Flow summary', 'event', 0],
      ],
    ],
    [
      'thoth-net',
      'THOTH network',
      'THOTH',
      'network',
      [
        ['throughput', 'Network throughput', 'Mbps', 1000, 79, 53],
        ['packet', 'Packet metadata', 'event', 0],
      ],
    ],
    [
      'prom',
      'Prometheus',
      'INFINITY',
      'exporter',
      [
        ['gpu', 'GPU utilization', '%', 1000, 49, 42],
        ['cpu', 'CPU utilization', '%', 1000, 29, 24],
        ['memory', 'Memory used', 'GB', 2000, 16, 3],
        ['temperature', 'GPU temperature', '°C', 2000, 60, 16],
        ['power', 'System power', 'W', 2000, 935, 310],
      ],
    ],
    [
      'thoth',
      'THOTH telemetry',
      'THOTH',
      'telemetry',
      [
        ['cpu', 'CPU utilization', '%', 1000, 25, 16],
        ['memory', 'Memory used', 'GB', 2000, 9, 2],
        ['storage', 'Storage used', '%', 5000, 53, 0.4],
        ['temperature', 'CPU temperature', '°C', 2000, 55, 6],
        ['power', 'System power', 'W', 5000, 99, 12],
      ],
    ],
    [
      'exporters',
      'Node exporters',
      'CHARON',
      'exporter',
      [
        ['disk', 'Storage I/O', 'MB/s', 2000, 39, 26],
        ['cpu', 'CPU utilization', '%', 2000, 34, 18],
        ['temp', 'CPU temperature', '°C', 5000, 58, 12],
      ],
    ],
    [
      'fridge',
      'Refrigerator plug',
      'Kitchen',
      'appliance',
      [
        ['power', 'Refrigerator power', 'W', 2000, 95, 83],
        ['voltage', 'Outlet voltage', 'V', 5000, 120, 1],
      ],
    ],
    [
      'ha',
      'Home Assistant',
      'Living room',
      'sensor',
      [
        ['temp', 'Room temperature', '°C', 5000, 21, 0.3],
        ['light', 'Light level', 'lx', 5000, 58, 17],
        ['state', 'Entity change', 'event', 0],
      ],
    ],
    ['mqtt', 'MQTT broker', 'CHARON', 'automation', [['message', 'MQTT events', 'event', 0]]],
    ['dagu', 'Dagu', 'INFINITY', 'workflow', [['run', 'Dagu executions', 'event', 0]]],
    ['logs', 'Service logs', 'THOTH', 'log', [['entry', 'Application logs', 'event', 0]]],
    ['frigate', 'Frigate', 'INFINITY', 'camera', [['motion', 'Detection metadata', 'event', 0]]],
    ['blueiris', 'Blue Iris', 'CHARON', 'camera', [['alert', 'Alert metadata', 'event', 0]]],
  ],
};
if (typeof module !== 'undefined') module.exports = CONFIG;
