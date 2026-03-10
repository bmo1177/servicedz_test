import { createContext, useState, useEffect, useContext } from 'react';
import api from '../services/api';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const initAuth = async () => {
            const token = localStorage.getItem('access_token');
            if (token) {
                try {
                    // Verify token or fetch user profile
                    // Since the backend uses JWT, we can try fetching the current user profile
                    const response = await api.get('/auth/me/'); // Adjust endpoint if needed
                    setUser(response.data);
                } catch (error) {
                    console.error("Failed to fetch user securely", error);
                    localStorage.removeItem('access_token');
                    localStorage.removeItem('refresh_token');
                }
            }
            setLoading(false);
        };
        initAuth();
    }, []);

    const login = async (credentials) => {
        const response = await api.post('/auth/login/', credentials);
        localStorage.setItem('access_token', response.data.access);
        localStorage.setItem('refresh_token', response.data.refresh);

        // Optionally refetch user data if login response doesn't contain user info
        // For now, let's assume it sends user data or we extract role from decoded token
        setUser(response.data.user || { role: 'demandeur' }); // Temporary mock if no user object
        return response.data;
    };

    const logout = () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        setUser(null);
    };

    return (
        <AuthContext.Provider value={{ user, login, logout, loading }}>
            {children}
        </AuthContext.Provider>
    );
};

export const useAuth = () => useContext(AuthContext);
