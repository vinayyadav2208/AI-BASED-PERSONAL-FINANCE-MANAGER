import React from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { LayoutDashboard, Receipt, TrendingUp, Sparkles, AlertTriangle, LogOut } from 'lucide-react';

const Layout = ({ children }) => {
    const { logout, user } = useAuth();
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    const navItems = [
        { name: 'Dashboard', icon: <LayoutDashboard size={20} />, path: '/' },
        { name: 'Track Expenses', icon: <Receipt size={20} />, path: '/tracker' },
        { name: 'Predictions', icon: <TrendingUp size={20} />, path: '/predictions' },
        { name: 'Recommendations', icon: <Sparkles size={20} />, path: '/recommendations' },
        { name: 'Anomalies', icon: <AlertTriangle size={20} />, path: '/anomalies' },
    ];

    return (
        <div style={{ display: 'flex', minHeight: '100vh', backgroundColor: 'var(--bg-dark)' }}>
            <div style={{ width: '260px', borderRight: '1px solid var(--border)', display: 'flex', flexDirection: 'column', padding: '1.5rem' }}>
                <div style={{ fontSize: '1.25rem', fontWeight: 'bold', marginBottom: '2.5rem' }}>💰 AI Finance</div>
                <nav style={{ flex: 1 }}>
                    {navItems.map((item) => (
                        <NavLink key={item.path} to={item.path} style={({ isActive }) => ({ display: 'flex', alignItems: 'center', gap: '0.75rem', padding: '0.75rem 1rem', borderRadius: '8px', textDecoration: 'none', color: isActive ? 'white' : 'var(--text-muted)', background: isActive ? 'rgba(99, 102, 241, 0.1)' : 'transparent' })}>
                            {item.icon} {item.name}
                        </NavLink>
                    ))}
                </nav>
                <div style={{ marginTop: 'auto' }}>
                    <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>{user?.username}</p>
                    <button onClick={handleLogout} style={{ background: 'transparent', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}>Logout</button>
                </div>
            </div>
            <main style={{ flex: 1, padding: '2.5rem' }}>{children}</main>
        </div>
    );
};

export default Layout;
