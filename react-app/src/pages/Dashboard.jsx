import React, { useEffect, useState } from 'react';
import { financeService } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend, Label } from 'recharts';

const Dashboard = () => {
    const [summary, setSummary] = useState(null);
    const [trend, setTrend] = useState([]);
    const [categories, setCategories] = useState([]);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const [sumRes, trendRes, catRes] = await Promise.all([
                    financeService.getSummary(),
                    financeService.getMonthlyTrend(),
                    financeService.getCategoryBreakdown()
                ]);
                setSummary(sumRes.data);
                setTrend(trendRes.data);
                const catData = Object.entries(catRes.data).map(([name, value]) => ({ name, value }));
                setCategories(catData);
            } catch (err) {
                console.error("Dashboard fetch error:", err);
            }
        };
        fetchData();
    }, []);

    const COLORS = ['#6366f1', '#8b5cf6', '#ec4899', '#f59e0b', '#10b981', '#ef4444', '#06b6d4'];

    return (
        <div>
            <h2 style={{ fontSize: '1.8rem', marginBottom: '1.5rem' }}>Dashboard Overview</h2>

            {/* KPI Cards */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '1.5rem', marginBottom: '2.5rem' }}>
                <div className="glass-card" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)', marginBottom: '0.5rem' }}>Total Income</p>
                    <h3 style={{ fontSize: '1.75rem', color: 'var(--success)' }}>₹{summary?.total_income.toLocaleString()}</h3>
                </div>
                <div className="glass-card" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)', marginBottom: '0.5rem' }}>Total Expenses</p>
                    <h3 style={{ fontSize: '1.75rem', color: 'var(--danger)' }}>₹{summary?.total_expenses.toLocaleString()}</h3>
                </div>
                <div className="glass-card" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)', marginBottom: '0.5rem' }}>Savings</p>
                    <h3 style={{ fontSize: '1.75rem', color: 'var(--primary)' }}>₹{summary?.savings.toLocaleString()}</h3>
                </div>
                <div className="glass-card" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)', marginBottom: '0.5rem' }}>Savings Rate</p>
                    <h3 style={{ fontSize: '1.75rem' }}>{(summary?.savings_rate * 100).toFixed(1)}%</h3>
                </div>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '1.5rem' }}>
                {/* Trend Chart */}
                <div className="glass-card" style={{ height: '400px' }}>
                    <h4 style={{ marginBottom: '1rem' }}>Monthly Trend</h4>
                    <ResponsiveContainer width="100%" height="90%">
                        <BarChart data={trend}>
                            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                            <XAxis dataKey="date" stroke="#94a3b8" />
                            <YAxis stroke="#94a3b8" />
                            <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155' }} />
                            <Legend />
                            <Bar dataKey="false" name="Expense" fill="#ef4444" radius={[4, 4, 0, 0]} />
                            <Bar dataKey="true" name="Income" fill="#10b981" radius={[4, 4, 0, 0]} />
                        </BarChart>
                    </ResponsiveContainer>
                </div>

                {/* Category Chart */}
                <div className="glass-card" style={{ height: '400px' }}>
                    <h4 style={{ marginBottom: '1rem' }}>Category Breakdown</h4>
                    <ResponsiveContainer width="100%" height="90%">
                        <PieChart>
                            <Pie
                                data={categories}
                                innerRadius={60}
                                outerRadius={80}
                                paddingAngle={5}
                                dataKey="value"
                                label={(entry) => entry.name}
                            >
                                {categories.map((entry, index) => (
                                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                ))}
                            </Pie>
                            <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155' }} />
                            <Legend />
                        </PieChart>
                    </ResponsiveContainer>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
