import React, { useEffect, useState } from 'react';
import { View, StyleSheet, FlatList, RefreshControl } from 'react-native';
import { Card, Title, Paragraph, List, Chip, ActivityIndicator, Text } from 'react-native-paper';
import api from '../../services/api';

const MyCommandesScreen = () => {
    const [commandes, setCommandes] = useState([]);
    const [loading, setLoading] = useState(true);
    const [refreshing, setRefreshing] = useState(false);

    const fetchCommandes = async () => {
        try {
            const response = await api.get('/commandes/me/'); // Adjust endpoint based on Group 3
            setCommandes(response.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
            setRefreshing(false);
        }
    };

    useEffect(() => {
        fetchCommandes();
    }, []);

    const onRefresh = () => {
        setRefreshing(true);
        fetchCommandes();
    };

    const getStatusColor = (status) => {
        switch (status) {
            case 'en_attente': return '#fbc02d';
            case 'acceptee': return '#4caf50';
            case 'terminee': return '#2196f3';
            case 'annulee': return '#f44336';
            default: return '#757575';
        }
    };

    const renderItem = ({ item }) => (
        <Card style={styles.card}>
            <Card.Content>
                <View style={styles.cardHeader}>
                    <Title style={styles.title}>Commande #{item.id}</Title>
                    <Chip style={{ backgroundColor: getStatusColor(item.statut) }} textStyle={{ color: 'white' }}>
                        {item.statut_display || item.statut}
                    </Chip>
                </View>
                <Paragraph numberOfLines={2}>{item.description}</Paragraph>
                <Text style={styles.date}>Le {new Date(item.date_creation).toLocaleDateString()}</Text>
            </Card.Content>
        </Card>
    );

    return (
        <View style={styles.container}>
            {loading ? (
                <ActivityIndicator style={styles.loader} />
            ) : (
                <FlatList
                    data={commandes}
                    keyExtractor={item => item.id.toString()}
                    renderItem={renderItem}
                    contentContainerStyle={styles.list}
                    ListEmptyComponent={
                        <View style={styles.emptyContainer}>
                            <Text>Vous n'avez pas encore de commandes.</Text>
                        </View>
                    }
                    refreshControl={
                        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
                    }
                />
            )}
        </View>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#f5f5f5',
    },
    list: {
        padding: 10,
    },
    card: {
        marginBottom: 10,
        borderRadius: 10,
    },
    cardHeader: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: 10,
    },
    title: {
        fontSize: 18,
    },
    date: {
        fontSize: 12,
        color: '#666',
        marginTop: 5,
    },
    loader: {
        marginTop: 50,
    },
    emptyContainer: {
        marginTop: 50,
        alignItems: 'center',
    },
});

export default MyCommandesScreen;
