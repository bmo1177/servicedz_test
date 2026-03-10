import React from 'react';
import { View, StyleSheet, ScrollView } from 'react-native';
import { Avatar, Title, Text, Button, List, Surface, Divider } from 'react-native-paper';
import { useAuth } from '../../context/AuthContext';

const ProfileScreen = () => {
    const { user, logout } = useAuth();

    return (
        <ScrollView style={styles.container}>
            <Surface style={styles.header} elevation={4}>
                <Avatar.Text
                    size={80}
                    label={user?.full_name?.substring(0, 2).toUpperCase() || 'U'}
                    style={styles.avatar}
                />
                <Title style={styles.name}>{user?.full_name || 'Utilisateur'}</Title>
                <Text style={styles.email}>{user?.email || 'email@example.com'}</Text>
                <Button mode="outlined" style={styles.editButton} onPress={() => { }}>
                    Modifier le profil
                </Button>
            </Surface>

            <View style={styles.section}>
                <List.Item
                    title="Mes Adresses"
                    left={props => <List.Icon {...props} icon="map-marker" />}
                    right={props => <List.Icon {...props} icon="chevron-right" />}
                    onPress={() => { }}
                />
                <Divider />
                <List.Item
                    title="Mes Favoris"
                    left={props => <List.Icon {...props} icon="heart" />}
                    right={props => <List.Icon {...props} icon="chevron-right" />}
                    onPress={() => { }}
                />
                <Divider />
                <List.Item
                    title="Paramètres"
                    left={props => <List.Icon {...props} icon="cog" />}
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
    name: {
        color: 'white',
        fontSize: 22,
    },
    email: {
        color: 'rgba(255,255,255,0.8)',
        marginBottom: 15,
    },
    editButton: {
        borderColor: 'white',
        borderRadius: 20,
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
