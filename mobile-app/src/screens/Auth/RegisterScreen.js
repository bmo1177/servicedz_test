import React, { useState } from 'react';
import { View, StyleSheet, KeyboardAvoidingView, Platform, ScrollView } from 'react-native';
import { TextInput, Button, Title, Text, Surface, HelperText, RadioButton } from 'react-native-paper';
import api from '../../services/api';

const RegisterScreen = ({ navigation }) => {
    const [name, setName] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [role, setRole] = useState('demandeur');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    const handleRegister = async () => {
        if (!name || !email || !password) {
            setError('Veuillez remplir tous les champs');
            return;
        }
        setError('');
        setLoading(true);
        try {
            await api.post('/auth/register/', {
                username: email, // Assuming username is email
                email,
                password,
                role,
                full_name: name
            });
            navigation.navigate('Login');
        } catch (err) {
            setError(err.response?.data?.message || 'Une erreur est survenue lors de l\'inscription');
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
                    <Title style={styles.title}>Inscription</Title>
                    <Text style={styles.subtitle}>Créez votre compte Tiaret Services</Text>

                    <TextInput
                        label="Nom complet"
                        value={name}
                        onChangeText={setName}
                        mode="outlined"
                        style={styles.input}
                    />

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

                    <Text style={styles.label}>Je suis un :</Text>
                    <RadioButton.Group onValueChange={value => setRole(value)} value={role}>
                        <View style={styles.radioItem}>
                            <RadioButton value="demandeur" />
                            <Text>Demandeur (Besoin d'un service)</Text>
                        </View>
                        <View style={styles.radioItem}>
                            <RadioButton value="prestataire" />
                            <Text>Prestataire (Propose un service)</Text>
                        </View>
                    </RadioButton.Group>

                    {error ? <HelperText type="error" visible={true}>{error}</HelperText> : null}

                    <Button
                        mode="contained"
                        onPress={handleRegister}
                        loading={loading}
                        disabled={loading}
                        style={styles.button}
                        contentStyle={styles.buttonContent}
                    >
                        S'inscrire
                    </Button>

                    <View style={styles.footer}>
                        <Text>Déjà un compte ?</Text>
                        <Button
                            mode="text"
                            onPress={() => navigation.navigate('Login')}
                            compact
                        >
                            Se connecter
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
    label: {
        marginTop: 10,
        fontWeight: 'bold',
        marginBottom: 5,
    },
    radioItem: {
        flexDirection: 'row',
        alignItems: 'center',
        marginBottom: 5,
    },
    button: {
        marginTop: 20,
        borderRadius: 8,
    },
    buttonContent: {
        paddingVertical: 6,
    },
    footer: {
        flexDirection: 'row',
        alignItems: 'center',
        justifyContent: 'center',
        marginTop: 20,
    },
});

export default RegisterScreen;
