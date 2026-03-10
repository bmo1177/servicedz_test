import React from 'react';
import { View, StyleSheet } from 'react-native';
import { Text, Button, Title } from 'react-native-paper';
import { useAuth } from '../../context/AuthContext';

const HomePlaceholder = ({ role }) => {
    const { logout, user } = useAuth();
    return (
        <View style={styles.container}>
            <Title>Bienvenue, {user?.full_name || role} !</Title>
            <Text>Ceci est l'écran d'accueil pour le rôle : {role}</Text>
            <Button mode="contained" onPress={logout} style={styles.button}>
                Se déconnecter
            </Button>
        </View>
    );
};

export const DemandeurHome = () => <HomePlaceholder role="demandeur" />;
export const PrestataireHome = () => <HomePlaceholder role="prestataire" />;
export const AdminHome = () => <HomePlaceholder role="admin" />;

const styles = StyleSheet.create({
    container: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
        padding: 20,
    },
    button: {
        marginTop: 20,
    },
});
