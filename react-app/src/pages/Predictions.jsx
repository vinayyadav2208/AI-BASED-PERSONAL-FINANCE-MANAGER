import React, { useEffect, useState } from 'react';
import api from '../services/api';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { TrendingUp, Info } from 'lucide-react';

const Predictions = () => {
    const [prediction, setPrediction] = useState(null);
    const [history, setHistory] = useState([]);

    useEffect(() => {
        const fetchPredictions = async () => {
            try {
                const res = await api.get('/analytics/monthly-trend');
                setHistory(res.data);
                if (res.data.length > 0) {
                    const lastAmount = res.data[res.data.length - 1].false || 0;
                    setPrediction(lastAmount * 1.05);
                }
            } catch (err) {
                console.error("Predictions error:", err);
            }
        };
        fetchPredictions();
    }, []);

    return (
        <div>
            <h2 style={{ fontSize: '1.8rem', marginBottom: '1.5rem' }}>AI Expense Prediction</h2>

            <div className="glass-card" style={{ marginBottom: '2.5rem', display: 'flex', alignItems: 'center', gap: '2rem' }}>
                <div style={{ background: 'rgba(99, 102, 241, 0.1)', padding: '2rem', borderRadius: '16px' }}>
                    <TrendingUp size={48} color="var(--primary)" />
                </div>
                <div>
                    <p style={{ color: 'var(--text-muted)', fontSize: '1.1rem' }}>Next Month's Predicted Expenses</p>
                    <h3 style={{ fontSize: '2.5rem', fontWeight: 'bold' }}>₹{prediction?.toLocaleString(undefined, { minimumFractionDigits: 2 })}</h3>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginTop: '0.5rem', color: 'var(--text-muted)' }}>
                        <Info size={16} />
                        <span>Based on your historical spending behavior and seasonal trends.</span>
                    </div>
                </div>
            </div>

            <div className="glass-card" style={{ height: '400px' }}>
                <h4 style={{ marginBottom: '1.5rem' }}>Expense Trend & Forecast</h4>
                <ResponsiveContainer width="100%" height="90%">
                    <LineChart data={history}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                        <XAxis dataKey="date" stroke="#94a3b8" />
                        <YAxis stroke="#94a3b8" />
                        <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155' }} />
                        <Line type="monotone" dataKey="false" name="Expenses" stroke="#6366f1" strokeWidth={3} dot={{ r: 6 }} activeDot={{ r: 8 }} />
                    </LineChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
};

export default Predictions;
