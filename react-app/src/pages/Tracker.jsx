import React, { useEffect, useState } from 'react';
import { financeService } from '../services/api';
import { Trash2, PlusCircle, CheckCircle } from 'lucide-react';

const Tracker = () => {
    const [transactions, setTransactions] = useState([]);
    const [formData, setFormData] = useState({ date: new Date().toISOString().split('T')[0], description: '', amount: '', payment_method: 'Cash', is_income: false });
    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState('');
    const [error, setError] = useState('');

    const fetchTransactions = async () => {
        try {
            const res = await financeService.getTransactions();
            setTransactions(res.data);
        } catch (err) {
            console.error("Fetch txns error:", err);
            if (err.response?.status === 401) {
                setError('Please login to view transactions');
            }
        }
    };

    useEffect(() => {
        fetchTransactions();
    }, []);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');
        setSuccess('');
        try {
            const submitData = {
                ...formData,
                amount: parseFloat(formData.amount)
            };
            await financeService.addTransaction(submitData);
            setSuccess('Transaction added and AI categorized!');
            setFormData({ date: new Date().toISOString().split('T')[0], description: '', amount: '', payment_method: 'Cash', is_income: false });
            fetchTransactions();
            setTimeout(() => setSuccess(''), 3000);
        } catch (err) {
            console.error("Add txn error:", err);
            const errorMsg = err.response?.data?.detail || err.response?.statusText || 'Failed to add transaction. Please check your internet connection.';
            setError(errorMsg);
            setTimeout(() => setError(''), 5000);
        } finally {
            setLoading(false);
        }
    };

    const handleDelete = async (id) => {
        try {
            await financeService.deleteTransaction(id);
            fetchTransactions();
        } catch (err) {
            console.error("Delete error:", err);
        }
    };

    return (
        <div>
            <h2 style={{ fontSize: '1.8rem', marginBottom: '1.5rem' }}>Transaction Tracker</h2>

            {/* Add Transaction Form */}
            <div className="glass-card" style={{ marginBottom: '2.5rem' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1.5rem' }}>
                    <PlusCircle color="var(--primary)" />
                    <h3 style={{ margin: 0 }}>Add New Transaction</h3>
                </div>

                <form onSubmit={handleSubmit} style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1.5rem' }}>
                    <div>
                        <label>Date</label>
                        <input type="date" className="input-field" value={formData.date} onChange={(e) => setFormData({ ...formData, date: e.target.value })} required />
                    </div>
                    <div>
                        <label>Description</label>
                        <input type="text" className="input-field" placeholder="e.g. Starbucks" value={formData.description} onChange={(e) => setFormData({ ...formData, description: e.target.value })} required />
                    </div>
                    <div>
                        <label>Amount</label>
                        <input type="number" className="input-field" placeholder="0.00" value={formData.amount} onChange={(e) => setFormData({ ...formData, amount: e.target.value })} required />
                    </div>
                    <div>
                        <label>Payment Method</label>
                        <select className="input-field" value={formData.payment_method} onChange={(e) => setFormData({ ...formData, payment_method: e.target.value })}>
                            <option>Cash</option>
                            <option>Debit Card</option>
                            <option>Credit Card</option>
                            <option>UPI</option>
                            <option>Bank Transfer</option>
                        </select>
                    </div>
                    <div style={{ display: 'flex', alignItems: 'center', paddingTop: '1.5rem' }}>
                        <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', cursor: 'pointer' }}>
                            <input type="checkbox" checked={formData.is_income} onChange={(e) => setFormData({ ...formData, is_income: e.target.checked })} />
                            Is this Income?
                        </label>
                    </div>
                    <div style={{ display: 'flex', alignItems: 'flex-end' }}>
                        <button type="submit" className="btn-primary" style={{ width: '100%' }} disabled={loading}>
                            {loading ? 'Processing...' : 'Add Transaction'}
                        </button>
                    </div>
                </form>
                {success && <div style={{ marginTop: '1rem', color: 'var(--success)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}><CheckCircle size={16} /> {success}</div>}
                {error && <div style={{ marginTop: '1rem', padding: '1rem', background: 'rgba(239, 68, 68, 0.1)', color: '#ef4444', borderRadius: '8px', border: '1px solid rgba(239, 68, 68, 0.3)' }}>{error}</div>}
            </div>

            {/* Transactions Table */}
            <div className="glass-card" style={{ padding: '0' }}>
                <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                    <thead>
                        <tr style={{ textAlign: 'left', borderBottom: '1px solid var(--border)' }}>
                            <th style={{ padding: '1rem 1.5rem' }}>Date</th>
                            <th style={{ padding: '1rem 1.5rem' }}>Description</th>
                            <th style={{ padding: '1rem 1.5rem' }}>Category</th>
                            <th style={{ padding: '1rem 1.5rem' }}>Method</th>
                            <th style={{ padding: '1rem 1.5rem' }}>Amount</th>
                            <th style={{ padding: '1rem 1.5rem' }}>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {transactions.map((txn) => (
                            <tr key={txn.id} style={{ borderBottom: '1px solid rgba(51, 65, 85, 0.5)' }}>
                                <td style={{ padding: '1rem 1.5rem' }}>{txn.date}</td>
                                <td style={{ padding: '1rem 1.5rem' }}>{txn.description}</td>
                                <td style={{ padding: '1rem 1.5rem' }}>
                                    <span style={{ background: 'rgba(99,102,241,0.1)', color: 'var(--primary)', padding: '0.2rem 0.6rem', borderRadius: '4px', fontSize: '0.85rem' }}>
                                        {txn.category}
                                    </span>
                                </td>
                                <td style={{ padding: '1rem 1.5rem' }}>{txn.payment_method}</td>
                                <td style={{ padding: '1rem 1.5rem', color: txn.is_income ? 'var(--success)' : 'var(--text-main)', fontWeight: 'bold' }}>
                                    {txn.is_income ? '+' : '-'}₹{txn.amount.toLocaleString()}
                                </td>
                                <td style={{ padding: '1rem 1.5rem' }}>
                                    <button onClick={() => handleDelete(txn.id)} style={{ background: 'transparent', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}>
                                        <Trash2 size={18} />
                                    </button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default Tracker;
