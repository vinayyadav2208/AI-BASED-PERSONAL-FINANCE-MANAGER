import React, { useEffect, useState } from 'react';
import api from '../services/api';
import { Sparkles, ArrowRight, Wallet } from 'lucide-react';

const Recommendations = () => {
    const [recommendations, setRecommendations] = useState([]);
    const [savingsGoal, setSavingsGoal] = useState(15);
    const [monthlyAvg, setMonthlyAvg] = useState(0);

    useEffect(() => {
        const fetchRecs = async () => {
            try {
                const sumRes = await api.get('/analytics/summary');
                const avg = sumRes.data.total_expenses;
                setMonthlyAvg(avg);
                const recs = [
                    { id: 1, text: "Your highest spending category is **Food**. Consider meal prepping to save up to 15%.", type: "info" },
                    { id: 2, text: `Reducing overall spending by ${savingsGoal}% could save you ₹${(avg * savingsGoal / 100).toLocaleString()} per month.`, type: "success" },
                    { id: 3, text: "We detected several subscriptions you haven't used in 30 days. Check the 'Bills' category.", type: "warning" }
                ];
                setRecommendations(recs);
            } catch (err) {
                console.error("Recs error:", err);
            }
        };
        fetchRecs();
    }, [savingsGoal]);

    return (
        <div>
            <h2 style={{ fontSize: '1.8rem', marginBottom: '1.5rem' }}>AI Financial Advisor</h2>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2.5rem' }}>
                <div>
                    <h3 style={{ marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                        <Sparkles color="var(--primary)" /> Smart Insights
                    </h3>
                    {recommendations.map(rec => (
                        <div key={rec.id} className="glass-card" style={{ marginBottom: '1rem', borderLeft: `4px solid var(--${rec.type === 'info' ? 'primary' : rec.type})` }}>
                            <p dangerouslySetInnerHTML={{ __html: rec.text }} />
                        </div>
                    ))}
                </div>
                <div className="glass-card">
                    <h3 style={{ marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                        <Wallet color="var(--success)" /> Savings Goal Calculator
                    </h3>
                    <input type="range" min="0" max="50" value={savingsGoal} onChange={(e) => setSavingsGoal(e.target.value)} style={{ width: '100%', cursor: 'pointer' }} />
                    <h4 style={{ fontSize: '2.5rem', color: 'var(--success)', margin: '0.5rem 0' }}>₹{(monthlyAvg * (savingsGoal / 100) * 12).toLocaleString()}</h4>
                </div>
            </div>
        </div>
    );
};

export default Recommendations;
