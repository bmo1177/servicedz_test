import React, { useEffect, useState } from 'react';
import { View, StyleSheet, FlatList, RefreshControl } from 'react-native';
import { List, FAB, Card, IconButton, Text, ActivityIndicator, Divider } from 'react-native-paper';
import api from '../../services/api';

const ServicesScreen = ({ navigation }) => {
    const [services, setServices] = useState([]);
    const [loading, setLoading] = useState(true);
    const [refreshing, setRefreshing] = useState(false);

    const fetchMyServices = async () => {
        try {
            const response = await api.get('/prestataire/services/me/'); // Adjust endpoint
            setServices(response.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
            setRefreshing(false);
        }
    };

    useEffect(() => {
        fetchMyServices();
    }, []);

    const onRefresh = () => {
        setRefreshing(true);
        fetchMyServices();
    };

    const handleDelete = async (id) => {
        try {
            await api.delete(`/prestataire/services/${id}/`);
            fetchMyServices();
        } catch (err) {
            console.error(err);
        }
    };

    const renderItem = ({ item }) => (
        <List.Item
            title={item.nom}
            description={`${item.prix_estime} DZD`}
            left={props => <List.Icon {...props} icon="tools" />}
            right={props => (
                <View style={styles.actions}>
                    <IconButton icon="pencil" onPress={() => { }} />
                    <IconButton icon="delete" onPress={() => handleDelete(item.id)} color="red" />
                </View>
            )}
            style={styles.listItem}
        />
    );

    return (
        <View style={styles.container}>
            {loading ? (
                <ActivityIndicator style={styles.loader} />
            ) : (
                <FlatList
                    data={services}
                    keyExtractor={item => item.id.toString()}
                    renderItem={renderItem}
                    ItemSeparatorComponent={Divider}
                    refreshControl={
                        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
                    }
                    ListEmptyComponent={
                        <View style={styles.emptyContainer}>
                            <Text>Vous n'avez pas encore ajouté de services.</Text>
                        </View>
                    }
                />
            )}
            <FAB
                style={styles.fab}
                icon="plus"
                onPress={() => { }}
                label="Ajouter un service"
            />
        </View>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: 'white',
    },
    listItem: {
        paddingVertical: 10,
    },
    actions: {
        flexDirection: 'row',
    },
    loader: {
        marginTop: 50,
    },
    emptyContainer: {
        marginTop: 50,
        alignItems: 'center',
    },
    fab: {
        position: 'absolute',
        margin: 16,
        right: 0,
        bottom: 0,
        backgroundColor: '#6200ee',
    },
});

export default ServicesScreen;
