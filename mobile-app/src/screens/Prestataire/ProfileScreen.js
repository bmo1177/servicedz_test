import React from 'react';
import { View, StyleSheet, ScrollView } from 'react-native';
import { Avatar, Title, Text, Button, List, Surface, Divider, Chip } from 'react-native-paper';
import { useAuth } from '../../context/AuthContext';

const ProfileScreen = () => {
    const { user, logout } = useAuth();

    return (
        <ScrollView style={styles.container}>
            <Surface style={styles.header} elevation={4}>
                <Avatar.Text
                    size={80}
                    label={user?.full_name?.substring(0, 2).toUpperCase() || 'P'}
                    style={styles.avatar}
                />
                <View style={styles.infoRow}>
                    <Title style={styles.name}>{user?.full_name || 'Prestataire'}</Title>
                    {user?.is_verified ? (
                        <Chip icon="check-decagram" style={styles.verifiedChip}>Vérifié</Chip>
                    ) : (
                        <Chip icon="alert-circle" style={styles.pendingChip}>En attente de vérification</Chip>
                    )}
                </View>
                <Text style={styles.email}>{user?.email || 'email@example.com'}</Text>
            </Surface>

            <View style={styles.section}>
                <List.Item
                    title="Informations Professionnelles"
                    left={props => <List.Icon {...props} icon="card-account-details" />}
                    right={props => <List.Icon {...props} icon="chevron-right" />}
                    onPress={() => { }}
                />
                <Divider />
                <List.Item
                    title="Mes Avis"
                    left={props => <List.Icon {...props} icon="star" />}
                    right={props => <List.Icon {...props} icon="chevron-right" />}
                    onPress={() => { }}
                />
                <Divider />
                <List.Item
                    title="Diplômes & Certificates"
                    left={props => <List.Icon {...props} icon="certificate" />}
                    right={props => <List.Icon {...props} icon="chevron-right" />}
                    onPress={() => { }}
                />
            </View>

            <Button
                mode="contained"
                color="#f44336"
                onPress={logout}
                style={styles.logoutButton}
            >
                Se déconnecter
            </Button>
        </ScrollView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#f5f5f5',
    },
    header: {
        padding: 30,
        alignItems: 'center',
        backgroundColor: '#6200ee',
        borderBottomLeftRadius: 30,
        borderBottomRightRadius: 30,
    },
    avatar: {
        backgroundColor: 'white',
        marginBottom: 15,
    },
    infoRow: {
        flexDirection: 'row',
        alignItems: 'center',
        marginBottom: 5,
    },
    name: {
        color: 'white',
        fontSize: 22,
        marginRight: 10,
    },
    verifiedChip: {
        backgroundColor: '#4caf50',
        height: 30,
    },
    pendingChip: {
        backgroundColor: '#fbc02d',
        height: 30,
    },
    email: {
        color: 'rgba(255,255,255,0.8)',
        marginBottom: 15,
    },
    section: {
        backgroundColor: 'white',
        marginTop: 20,
        marginHorizontal: 15,
        borderRadius: 15,
        overflow: 'hidden',
    },
    logoutButton: {
        margin: 20,
        borderRadius: 10,
        backgroundColor: '#f44336',
    },
});

export default ProfileScreen;
