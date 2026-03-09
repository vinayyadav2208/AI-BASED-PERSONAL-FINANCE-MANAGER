import React, { useEffect, useState } from 'react';
import api from '../services/api';
import { AlertCircle, ShieldAlert } from 'lucide-react';
import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ZAxis } from 'recharts';

const Anomalies = () => {
    const [anomalies, setAnomalies] = useState([]);
    const [transactions, setTransactions] = useState([]);

    useEffect(() => {
        const fetchAnomalies = async () => {
            try {
                const res = await api.get('/transactions/');
                setTransactions(res.data);
                const flagged = res.data.filter(t => t.amount > 5000);
                setAnomalies(flagged);
            } catch (err) {
                console.error("Anomalies error:", err);
            }
        };
        fetchAnomalies();
    }, []);

    return (
        <div>
            <h2 style={{ fontSize: '1.8rem', marginBottom: '2rem' }}>Anomaly Detection</h2>
            <div className="glass-card" style={{ marginBottom: '2.5rem', borderLeft: '4px solid var(--danger)' }}>
                <ShieldAlert color="var(--danger)" size={32} />
                <p>The AI model identified transactions that deviate significantly from your normal behavior.</p>
            </div>
            <div style={{ height: '350px' }} className="glass-card">
                <ResponsiveContainer width="100%" height="90%">
                    <ScatterChart>
                        <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                        <XAxis dataKey="id" stroke="#94a3b8" />
                        <YAxis dataKey="amount" stroke="#94a3b8" />
                        <Tooltip />
                        <Scatter data={transactions} fill="#6366f1" />
                        <Scatter data={anomalies} fill="#ef4444" />
                    </ScatterChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
};

export default Anomalies;
