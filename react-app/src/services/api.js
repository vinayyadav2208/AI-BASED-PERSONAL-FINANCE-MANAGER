import axios from 'axios';

const API_URL = 'http://localhost:8000';

const api = axios.create({
    baseURL: API_URL,
});

api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export const authService = {
    login: async (username, password) => {
        const formData = new FormData();
        formData.append('username', username);
        formData.append('password', password);
        const response = await api.post('/auth/login', formData);
        return response.data;
    },
    signup: async (userData) => {
        const response = await api.post('/auth/signup', userData);
        return response.data;
    }
};

export const financeService = {
    getSummary: () => api.get('/analytics/summary'),
    getMonthlyTrend: () => api.get('/analytics/monthly-trend'),
    getCategoryBreakdown: () => api.get('/analytics/category-breakdown'),
    getTransactions: () => api.get('/transactions/'),
    addTransaction: (data) => api.post('/transactions/', data),
    deleteTransaction: (id) => api.delete(`/transactions/${id}`)
};

export default api;
