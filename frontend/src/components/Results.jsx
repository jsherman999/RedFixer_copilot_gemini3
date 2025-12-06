import React from 'react';
import { CheckCircle, XCircle, AlertTriangle } from 'lucide-react';

export default function Results({ scanResults, hackResults }) {
  if (!scanResults && !hackResults) return null;

  return (
    <div className="bg-white p-6 rounded-lg shadow-md w-full max-w-2xl">
      <h2 className="text-xl font-bold mb-4">Assessment Results</h2>
      
      {scanResults && scanResults.map((res, idx) => (
        <div key={idx} className="border-b pb-4 mb-4 last:border-0">
          <div className="flex items-center justify-between">
            <span className="font-mono text-lg">{res.host}</span>
            <span className={`flex items-center gap-1 px-3 py-1 rounded-full text-sm font-bold ${res.status === 'vulnerable' ? 'bg-red-100 text-red-800' : 'bg-green-100 text-green-800'}`}>
              {res.status === 'vulnerable' ? <XCircle size={16}/> : <CheckCircle size={16}/>}
              {res.status.toUpperCase()}
            </span>
          </div>
          <div className="mt-2 text-sm text-gray-600">OS: {res.os_release}</div>
          {res.details && res.details.length > 0 && (
            <div className="mt-3 bg-gray-50 p-3 rounded">
              <p className="font-semibold text-red-700">Vulnerable Packages:</p>
              <ul className="list-disc list-inside">
                {res.details.map((pkg, i) => (
                  <li key={i} className="font-mono text-sm">{pkg.package} (Fix: {pkg.fix_version})</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      ))}

      {hackResults && (
        <div>
          <div className="flex items-center gap-2 mb-3">
            <AlertTriangle className="text-purple-600" />
            <h3 className="font-bold text-purple-900">AI Forensic Analysis</h3>
          </div>
          <div className="space-y-4">
            {hackResults.results.map((res, idx) => (
              <div key={idx} className="bg-gray-900 text-gray-100 p-4 rounded-md font-mono text-sm overflow-x-auto">
                <div className="text-gray-400 mb-1">$ {res.command}</div>
                <pre className="whitespace-pre-wrap">{res.output || res.error || "(No output)"}</pre>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
