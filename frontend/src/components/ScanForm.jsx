import React, { useState } from 'react';
import axios from 'axios';
import { ShieldAlert, Search, Terminal } from 'lucide-react';

const API_URL = "http://localhost:8000/api/v1";

export default function ScanForm({ onScanComplete, onHackComplete }) {
  const [host, setHost] = useState('');
  const [cve, setCve] = useState('');
  const [loading, setLoading] = useState(false);
  const [mode, setMode] = useState('scan'); // 'scan' or 'hack'

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      if (mode === 'scan') {
        const response = await axios.post(`${API_URL}/scan`, {
          hosts: [host],
          cve_id: cve
        });
        onScanComplete(response.data);
      } else {
        const response = await axios.post(`${API_URL}/find-hacks`, {
          host: host,
          cve_id: cve
        });
        onHackComplete(response.data);
      }
    } catch (error) {
      console.error("Scan failed", error);
      alert("Scan failed: " + error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded-lg shadow-md max-w-md w-full">
      <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
        <ShieldAlert className="text-red-600" />
        New Assessment
      </h2>
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700">Target Host (IP/Hostname)</label>
          <input
            type="text"
            value={host}
            onChange={(e) => setHost(e.target.value)}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-red-500 focus:ring-red-500 sm:text-sm p-2 border"
            placeholder="192.168.1.100"
            required
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">CVE / RHSA ID</label>
          <input
            type="text"
            value={cve}
            onChange={(e) => setCve(e.target.value)}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-red-500 focus:ring-red-500 sm:text-sm p-2 border"
            placeholder="CVE-2023-1234"
            required
          />
        </div>
        
        <div className="flex gap-4">
          <button
            type="button"
            onClick={() => setMode('scan')}
            className={`flex-1 py-2 px-4 rounded-md flex items-center justify-center gap-2 ${mode === 'scan' ? 'bg-red-600 text-white' : 'bg-gray-100 text-gray-700'}`}
          >
            <Search size={18} /> Scan
          </button>
          <button
            type="button"
            onClick={() => setMode('hack')}
            className={`flex-1 py-2 px-4 rounded-md flex items-center justify-center gap-2 ${mode === 'hack' ? 'bg-purple-600 text-white' : 'bg-gray-100 text-gray-700'}`}
          >
            <Terminal size={18} /> Find Hacks
          </button>
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-black text-white py-2 px-4 rounded-md hover:bg-gray-800 disabled:opacity-50"
        >
          {loading ? 'Processing...' : 'Run Assessment'}
        </button>
      </form>
    </div>
  );
}
