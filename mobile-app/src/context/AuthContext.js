import { createContext, useState, useEffect, useContext } from 'react';
import api from '../services/api';
import * as SecureStore from 'expo-secure-store';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const initAuth = async () => {
            const token = await SecureStore.getItemAsync('access_token');
            if (token) {
                try {
                    // Verify token or fetch user profile
                    const response = await api.get('/auth/me/'); // Adjust endpoint if needed
                    setUser(response.data);
                } catch (error) {
                    console.error("Failed to fetch user securely", error);
                    await SecureStore.deleteItemAsync('access_token');
                    await SecureStore.deleteItemAsync('refresh_token');
                }
            }
            setLoading(false);
        };
        initAuth();
    }, []);

    const login = async (credentials) => {
        const response = await api.post('/auth/login/', credentials);
        await SecureStore.setItemAsync('access_token', response.data.access);
        await SecureStore.setItemAsync('refresh_token', response.data.refresh);

        // Optionally refetch user data if login response doesn't contain user info
        setUser(response.data.user || { role: 'demandeur' }); // Temporary mock if no user object
        return response.data;
    };

    const logout = async () => {
        await SecureStore.deleteItemAsync('access_token');
        await SecureStore.deleteItemAsync('refresh_token');
        setUser(null);
    };

    return (
        <AuthContext.Provider value={{ user, login, logout, loading }}>
            {children}
        </AuthContext.Provider>
    );
};

export const useAuth = () => useContext(AuthContext);
