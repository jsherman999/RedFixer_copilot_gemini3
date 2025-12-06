import React, { useState } from 'react';
import ScanForm from './components/ScanForm';
import Results from './components/Results';

function App() {
  const [scanResults, setScanResults] = useState(null);
  const [hackResults, setHackResults] = useState(null);

  const handleScanComplete = (data) => {
    setScanResults(data);
    setHackResults(null);
  };

  const handleHackComplete = (data) => {
    setHackResults(data);
    setScanResults(null);
  };

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <header className="mb-8 text-center">
        <h1 className="text-4xl font-extrabold text-red-700 tracking-tight">RedFixer</h1>
        <p className="text-gray-600 mt-2">RHEL9 Vulnerability Assessment & Remediation Platform</p>
      </header>

      <main className="flex flex-col items-center gap-8">
        <ScanForm onScanComplete={handleScanComplete} onHackComplete={handleHackComplete} />
        <Results scanResults={scanResults} hackResults={hackResults} />
      </main>
    </div>
  );
}

export default App;
