import React, { useEffect, useState } from 'react';
import { View, StyleSheet, FlatList, RefreshControl } from 'react-native';
import { Card, Title, Paragraph, Button, List, Chip, Text, ActivityIndicator } from 'react-native-paper';
import api from '../../services/api';

const JobsScreen = () => {
    const [jobs, setJobs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [refreshing, setRefreshing] = useState(false);

    const fetchJobs = async () => {
        try {
            const response = await api.get('/commandes/incoming/'); // Adjust endpoint
            setJobs(response.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
            setRefreshing(false);
        }
    };

    useEffect(() => {
        fetchJobs();
    }, []);

    const onRefresh = () => {
        setRefreshing(true);
        fetchJobs();
    };

    const handleAction = async (id, action) => {
        try {
            await api.post(`/commandes/${id}/${action}/`); // e.g. /accept/, /complete/
            fetchJobs();
        } catch (err) {
            console.error(err);
        }
    };

    const renderItem = ({ item }) => (
        <Card style={styles.card}>
            <Card.Content>
                <View style={styles.cardHeader}>
                    <Title>Job #{item.id}</Title>
                    <Chip mode="outlined">{item.statut}</Chip>
                </View>
                <Paragraph>{item.description}</Paragraph>
                <List.Item
                    title={item.demandeur_name}
                    description={item.demandeur_location || 'Lieu non spécifié'}
                    left={props => <List.Icon {...props} icon="account" />}
                />
            </Card.Content>
            <Card.Actions>
                {item.statut === 'en_attente' && (
                    <>
                        <Button onPress={() => handleAction(item.id, 'reject')} color="red">Refuser</Button>
                        <Button onPress={() => handleAction(item.id, 'accept')}>Accepter</Button>
                    </>
                )}
                {item.statut === 'acceptee' && (
                    <Button onPress={() => handleAction(item.id, 'complete')}>Terminer le job</Button>
                )}
            </Card.Actions>
        </Card>
    );

    return (
        <View style={styles.container}>
            {loading ? (
                <ActivityIndicator style={styles.loader} />
            ) : (
                <FlatList
                    data={jobs}
                    keyExtractor={item => item.id.toString()}
                    renderItem={renderItem}
                    contentContainerStyle={styles.list}
                    refreshControl={
                        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
                    }
                    ListEmptyComponent={
                        <View style={styles.emptyContainer}>
                            <Text>Aucun job disponible pour le moment.</Text>
                        </View>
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
        marginBottom: 15,
        borderRadius: 12,
    },
    cardHeader: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: 10,
    },
    loader: {
        marginTop: 50,
    },
    emptyContainer: {
        marginTop: 50,
        alignItems: 'center',
    },
});

export default JobsScreen;
