import { useState } from 'react';
import axios from 'axios';
import { Upload, FileText, Download, CheckCircle, AlertTriangle, CreditCard, Activity, ChevronRight, ShieldCheck } from 'lucide-react';
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { saveAs } from 'file-saver';

function App() {
  const [file, setFile] = useState(null);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [dragActive, setDragActive] = useState(false);

  // Handle drag events for the upload area
  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
      setData(null);
      setError('');
    }
  };

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setData(null);
    setError('');
  };

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a file first.");
      return;
    }
    const formData = new FormData();
    formData.append('file', file);
    setLoading(true);

    try {
      const response = await axios.post('http://127.0.0.1:8000/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      setData(response.data);
    } catch (err) {
      setError("Server connection failed. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  const downloadCSV = () => {
    if (!data) return;
    const csvContent = Object.entries(data.extracted)
      .map(([k, v]) => `${k},${v || ''}`)
      .join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    saveAs(blob, `statement_analysis_${Date.now()}.csv`);
  };

  return (
    <div className="min-h-screen bg-slate-50 selection:bg-blue-100 text-slate-800 font-sans">
      
      {/* PROFESSIONAL NAVBAR */}
      <nav className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-slate-200 px-6 py-4">
        <div className="max-w-7xl mx-auto flex justify-between items-center">
          <div className="flex items-center gap-2 group cursor-pointer">
            <div className="bg-gradient-to-tr from-blue-600 to-indigo-600 p-2 rounded-lg shadow-lg shadow-blue-500/20 group-hover:scale-105 transition-transform">
              <CreditCard className="text-white" size={24} />
            </div>
            <div>
              <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-slate-800 to-slate-600">
                FinParser<span className="text-blue-600">.ai</span>
              </h1>
              <p className="text-xs text-slate-400 font-medium tracking-wide">INTELLIGENT STATEMENT ANALYZER</p>
            </div>
          </div>
          <div className="hidden md:flex items-center gap-6 text-sm font-medium text-slate-600">
            <span className="flex items-center gap-1.5"><ShieldCheck size={16} className="text-green-500"/> Secure Processing</span>
            <span className="bg-slate-100 px-3 py-1 rounded-full text-xs font-bold text-slate-500 border border-slate-200">v2.0 Beta</span>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto p-6 md:p-10 grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* --- LEFT COLUMN: UPLOAD AREA --- */}
        <div className="lg:col-span-4 space-y-6">
          
          {/* Upload Card */}
          <div className="bg-white rounded-2xl shadow-xl shadow-slate-200/50 border border-slate-100 overflow-hidden">
            <div className="p-6 border-b border-slate-50 bg-slate-50/50">
              <h2 className="text-lg font-bold text-slate-800 flex items-center gap-2">
                <Upload className="text-blue-600" size={20} /> 
                Upload Document
              </h2>
            </div>
            
            <div className="p-6">
              <div 
                className={`relative border-2 border-dashed rounded-xl p-8 text-center transition-all duration-300 ${
                  dragActive 
                    ? "border-blue-500 bg-blue-50 scale-[1.02]" 
                    : "border-slate-300 hover:border-blue-400 hover:bg-slate-50"
                }`}
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
              >
                <input 
                  type="file" 
                  accept=".pdf" 
                  onChange={handleFileChange}
                  className="hidden" 
                  id="file-upload"
                />
                <label htmlFor="file-upload" className="cursor-pointer flex flex-col items-center">
                  <div className={`p-4 rounded-full mb-3 transition-colors ${file ? 'bg-blue-100 text-blue-600' : 'bg-slate-100 text-slate-400'}`}>
                    {file ? <FileText size={32} /> : <Upload size={32} />}
                  </div>
                  <span className="text-sm font-semibold text-slate-700">
                    {file ? file.name : "Click or Drag PDF Here"}
                  </span>
                  <span className="text-xs text-slate-400 mt-1">Supported formats: PDF only</span>
                </label>
              </div>

              <button 
                onClick={handleUpload}
                disabled={loading || !file}
                className="mt-6 w-full bg-gradient-to-r from-blue-600 to-indigo-700 text-white py-3.5 rounded-xl font-semibold shadow-lg shadow-blue-500/30 hover:shadow-blue-500/40 hover:-translate-y-0.5 transition-all disabled:opacity-50 disabled:shadow-none disabled:translate-y-0"
              >
                {loading ? (
                  <span className="flex items-center justify-center gap-2">
                    <svg className="animate-spin h-5 w-5 text-white" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"></circle>
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                    </svg>
                    Processing...
                  </span>
                ) : 'Analyze Statement'}
              </button>
              
              {error && (
                <div className="mt-4 p-3 bg-red-50 text-red-600 text-sm rounded-lg border border-red-100 flex items-center gap-2 animate-fade-in">
                  <AlertTriangle size={16} /> {error}
                </div>
              )}
            </div>
          </div>

          {/* Tips Card */}
          {!data && (
            <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-2xl p-6 text-white shadow-xl">
              <h3 className="font-bold flex items-center gap-2 mb-3">
                <Activity size={18} className="text-blue-400"/> Pro Tip
              </h3>
              <p className="text-sm text-slate-300 leading-relaxed">
                Regularly checking your statement due dates helps improve your credit score. This tool helps you visualize your payment split instantly.
              </p>
            </div>
          )}
        </div>

        {/* --- RIGHT COLUMN: DASHBOARD RESULTS --- */}
        <div className="lg:col-span-8">
          {!data ? (
            <div className="h-full flex flex-col items-center justify-center text-slate-400 min-h-[500px] border-2 border-dashed border-slate-200 rounded-3xl bg-slate-50/50">
              <div className="bg-white p-6 rounded-full shadow-sm mb-4">
                <Activity size={48} className="text-slate-300" />
              </div>
              <h3 className="text-lg font-semibold text-slate-600">Ready to Analyze</h3>
              <p className="text-sm">Upload a bank statement to see visual insights</p>
            </div>
          ) : (
            <div className="space-y-6 animate-fade-in">
              
              {/* TOP ROW: HEADLINES */}
              <div className="flex flex-col md:flex-row gap-4 items-start md:items-center justify-between bg-white p-6 rounded-2xl shadow-sm border border-slate-100">
                <div>
                  <h2 className="text-2xl font-bold text-slate-800 flex items-center gap-2">
                    {data.bank_name}
                    {data.bank_name !== "Unknown Bank" && <CheckCircle size={20} className="text-green-500" />}
                  </h2>
                  <p className="text-slate-500 text-sm mt-1">Statement Period: <span className="font-medium text-slate-700">{data.extracted.statement_period || "N/A"}</span></p>
                </div>
                <div className={`px-4 py-2 rounded-xl text-sm font-bold border ${data.analysis.health_status === 'Good' || data.analysis.health_status === 'Stable' ? 'bg-green-50 text-green-700 border-green-200' : 'bg-amber-50 text-amber-700 border-amber-200'}`}>
                  Health: {data.analysis.health_status}
                </div>
              </div>

              {/* MIDDLE ROW: METRICS & CHART */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                
                {/* METRICS GRID */}
                <div className="grid grid-cols-1 gap-4">
                  <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:shadow-md transition-shadow group">
                    <p className="text-slate-500 text-xs font-bold uppercase tracking-wider mb-2">Total Amount Due</p>
                    <p className="text-3xl font-extrabold text-slate-800 group-hover:text-blue-600 transition-colors">
                      {data.extracted.total_due || "—"}
                    </p>
                  </div>
                  
                  <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:shadow-md transition-shadow">
                    <p className="text-slate-500 text-xs font-bold uppercase tracking-wider mb-2">Payment Due Date</p>
                    <p className="text-2xl font-bold text-red-500 flex items-center gap-2">
                      {data.extracted.due_date || "—"}
                      <AlertTriangle size={18} className="opacity-50"/>
                    </p>
                  </div>

                  <div className="bg-blue-50 p-6 rounded-2xl border border-blue-100">
                     <h4 className="font-bold text-blue-900 flex items-center gap-2 mb-2">
                       <Activity size={18}/> Financial Insight
                     </h4>
                     <p className="text-sm text-blue-800 leading-relaxed">
                       {data.analysis.advice}
                     </p>
                  </div>
                </div>

                {/* CHART CARD */}
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 flex flex-col items-center justify-center relative overflow-hidden">
                   <h3 className="absolute top-6 left-6 font-bold text-slate-700 text-sm">Payment Breakdown</h3>
                   <div className="w-full h-64 mt-4">
                     <ResponsiveContainer width="100%" height="100%">
                       <PieChart>
                         <Pie 
                           data={data.analysis.chart_data} 
                           cx="50%" cy="50%" 
                           innerRadius={60} 
                           outerRadius={80} 
                           paddingAngle={5}
                           dataKey="value"
                         >
                           {data.analysis.chart_data.map((entry, index) => (
                             <Cell key={`cell-${index}`} fill={entry.fill} strokeWidth={0} />
                           ))}
                         </Pie>
                         <Tooltip 
                            contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }}
                         />
                         <Legend verticalAlign="bottom" height={36} iconType="circle"/>
                       </PieChart>
                     </ResponsiveContainer>
                   </div>
                </div>
              </div>

              {/* BOTTOM ROW: DETAILS TABLE */}
              <div className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
                <div className="px-6 py-4 border-b border-slate-50 bg-slate-50/50 flex justify-between items-center">
                  <h3 className="font-bold text-slate-700">Detailed Extracted Data</h3>
                  <button onClick={downloadCSV} className="text-blue-600 hover:text-blue-700 text-sm font-semibold flex items-center gap-1">
                    <Download size={16} /> Export CSV
                  </button>
                </div>
                <div className="divide-y divide-slate-50">
                  {Object.entries(data.extracted).map(([key, value]) => (
                    <div key={key} className="flex justify-between px-6 py-4 hover:bg-slate-50 transition-colors">
                      <span className="text-slate-500 capitalize font-medium flex items-center gap-2">
                         <ChevronRight size={14} className="text-slate-300"/> {key.replace('_', ' ')}
                      </span>
                      <span className="font-semibold text-slate-800">{value || <span className="text-slate-300 italic">Not Found</span>}</span>
                    </div>
                  ))}
                </div>
              </div>

            </div>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;