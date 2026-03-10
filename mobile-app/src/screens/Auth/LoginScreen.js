import React, { useState } from 'react';
import { View, StyleSheet, KeyboardAvoidingView, Platform, ScrollView } from 'react-native';
import { TextInput, Button, Title, Text, Surface, HelperText } from 'react-native-paper';
import { useAuth } from '../../context/AuthContext';

const LoginScreen = ({ navigation }) => {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);
    const { login } = useAuth();

    const handleLogin = async () => {
        if (!email || !password) {
            setError('Veuillez remplir tous les champs');
            return;
        }
        setError('');
        setLoading(true);
        try {
            await login({ email, password });
            // Navigation is handled by AppNavigator based on auth state
        } catch (err) {
            setError(err.response?.data?.detail || 'Email ou mot de passe incorrect');
        } finally {
            setLoading(false);
        }
    };

    return (
        <KeyboardAvoidingView
            behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
            style={styles.container}
        >
            <ScrollView contentContainerStyle={styles.scrollContainer}>
                <Surface style={styles.surface} elevation={4}>
                    <Title style={styles.title}>Tiaret Services</Title>
                    <Text style={styles.subtitle}>Connectez-vous pour continuer</Text>

                    <TextInput
                        label="Email"
                        value={email}
                        onChangeText={setEmail}
                        mode="outlined"
                        autoCapitalize="none"
                        keyboardType="email-address"
                        style={styles.input}
                    />

                    <TextInput
                        label="Mot de passe"
                        value={password}
                        onChangeText={setPassword}
                        mode="outlined"
                        secureTextEntry
                        style={styles.input}
                    />

                    {error ? <HelperText type="error" visible={true}>{error}</HelperText> : null}

                    <Button
                        mode="contained"
                        onPress={handleLogin}
                        loading={loading}
                        disabled={loading}
                        style={styles.button}
                        contentStyle={styles.buttonContent}
                    >
                        Se connecter
                    </Button>

                    <Button
                        mode="text"
                        onPress={() => navigation.navigate('ForgotPassword')}
                        style={styles.linkButton}
                    >
                        Mot de passe oublié ?
                    </Button>

                    <View style={styles.footer}>
                        <Text>Pas encore de compte ?</Text>
                        <Button
                            mode="text"
                            onPress={() => navigation.navigate('Register')}
                            compact
                        >
                            S'inscrire
                        </Button>
                    </View>
                </Surface>
            </ScrollView>
        </KeyboardAvoidingView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#f5f5f5',
    },
    scrollContainer: {
        flexGrow: 1,
        justifyContent: 'center',
        padding: 20,
    },
    surface: {
        padding: 25,
        borderRadius: 15,
        backgroundColor: 'white',
    },
    title: {
        fontSize: 28,
        fontWeight: 'bold',
        textAlign: 'center',
        color: '#6200ee',
        marginBottom: 5,
    },
    subtitle: {
        textAlign: 'center',
        color: '#666',
        marginBottom: 25,
    },
    input: {
        marginBottom: 12,
    },
    button: {
        marginTop: 10,
        borderRadius: 8,
    },
    buttonContent: {
        paddingVertical: 6,
    },
    linkButton: {
        marginTop: 5,
    },
    footer: {
        flexDirection: 'row',
        alignItems: 'center',
        justifyContent: 'center',
        marginTop: 20,
    },
});

export default LoginScreen;
