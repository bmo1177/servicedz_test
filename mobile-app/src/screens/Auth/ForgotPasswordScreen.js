import React, { useState } from 'react';
import { StyleSheet, KeyboardAvoidingView, Platform, ScrollView } from 'react-native';
import { TextInput, Button, Title, Text, Surface, HelperText } from 'react-native-paper';
import api from '../../services/api';

const ForgotPasswordScreen = ({ navigation }) => {
    const [email, setEmail] = useState('');
    const [message, setMessage] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    const handleReset = async () => {
        if (!email) {
            setError('Veuillez entrer votre email');
            return;
        }
        setError('');
        setMessage('');
        setLoading(true);
        try {
            await api.post('/auth/password-reset/', { email });
            setMessage('Un email de réinitialisation vous a été envoyé.');
        } catch (err) {
            setError(err.response?.data?.detail || 'Une erreur est survenue');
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
                    <Title style={styles.title}>Mot de passe oublié</Title>
                    <Text style={styles.subtitle}>Entrez votre email pour réinitialiser votre mot de passe</Text>

                    <TextInput
                        label="Email"
                        value={email}
                        onChangeText={setEmail}
                        mode="outlined"
                        autoCapitalize="none"
                        keyboardType="email-address"
                        style={styles.input}
                    />

                    {error ? <HelperText type="error" visible={true}>{error}</HelperText> : null}
                    {message ? <Text style={styles.success}>{message}</Text> : null}

                    <Button
                        mode="contained"
                        onPress={handleReset}
                        loading={loading}
                        disabled={loading}
                        style={styles.button}
                    >
                        Envoyer
                    </Button>

                    <Button
                        mode="text"
                        onPress={() => navigation.goBack()}
                        style={styles.linkButton}
                    >
                        Retour à la connexion
                    </Button>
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
        fontSize: 24,
        fontWeight: 'bold',
        textAlign: 'center',
        color: '#6200ee',
        marginBottom: 10,
    },
    subtitle: {
        textAlign: 'center',
        color: '#666',
        marginBottom: 20,
    },
    input: {
        marginBottom: 12,
    },
    success: {
        color: 'green',
        textAlign: 'center',
        marginBottom: 10,
    },
    button: {
        marginTop: 10,
        borderRadius: 8,
    },
    linkButton: {
        marginTop: 15,
    },
});

export default ForgotPasswordScreen;
