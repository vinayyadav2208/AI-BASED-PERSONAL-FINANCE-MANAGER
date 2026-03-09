import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Login from './pages/Login';
import Signup from './pages/Signup';
import Dashboard from './pages/Dashboard';
import Layout from './components/Layout';
import Tracker from './pages/Tracker';
import Predictions from './pages/Predictions';
import Recommendations from './pages/Recommendations';
import Anomalies from './pages/Anomalies';

const ProtectedRoute = ({ children }) => {
    const { user, loading } = useAuth();
    if (loading) return <div>Loading...</div>;
    if (!user) return <Navigate to="/login" />;
    return <Layout>{children}</Layout>;
};

function App() {
    return (
        <AuthProvider>
            <BrowserRouter>
                <Routes>
                    <Route path="/login" element={<Login />} />
                    <Route path="/signup" element={<Signup />} />
                    <Route
                        path="/"
                        element={
                            <ProtectedRoute>
                                <Dashboard />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/tracker"
                        element={
                            <ProtectedRoute>
                                <Tracker />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/predictions"
                        element={
                            <ProtectedRoute>
                                <Predictions />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/recommendations"
                        element={
                            <ProtectedRoute>
                                <Recommendations />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/anomalies"
                        element={
                            <ProtectedRoute>
                                <Anomalies />
                            </ProtectedRoute>
                        }
                    />
                    <Route path="*" element={<Navigate to="/" />} />
                </Routes>
            </BrowserRouter>
        </AuthProvider>
    );
}

export default App;
