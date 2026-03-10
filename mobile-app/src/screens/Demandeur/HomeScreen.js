import React, { useEffect, useState } from 'react';
import { View, StyleSheet, FlatList, RefreshControl, ScrollView, Text } from 'react-native';
import { Card, Title, Paragraph, Searchbar, ActivityIndicator, FAB, Badge } from 'react-native-paper';
import api from '../../services/api';

const HomeScreen = ({ navigation }) => {
    const [services, setServices] = useState([]);
    const [recommendations, setRecommendations] = useState([]);
    const [search, setSearch] = useState('');
    const [loading, setLoading] = useState(true);
    const [refreshing, setRefreshing] = useState(false);

    const fetchAllData = async () => {
        try {
            // Fetch normal services
            const servicesResponse = await api.get('/prestataires/services/'); // Adjust endpoint based on Group 2
            setServices(servicesResponse.data);
            
            // Fetch AI Recommendations (for-you)
            const aiResponse = await api.get('/ai/recommendations/for-you/');
            setRecommendations(aiResponse.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
            setRefreshing(false);
        }
    };

    useEffect(() => {
        fetchAllData();
    }, []);

    const onRefresh = () => {
        setRefreshing(true);
        fetchAllData();
    };

    const renderService = ({ item }) => (
        <Card style={styles.card} onPress={() => navigation.navigate('CreateCommande', { service: item })}>
            <Card.Cover source={{ uri: item.image || 'https://picsum.photos/700' }} />
            <Card.Content>
                <Title>{item.nom}</Title>
                <Paragraph>{item.description}</Paragraph>
                <Paragraph style={styles.price}>{item.prix_estime} DZD</Paragraph>
            </Card.Content>
        </Card>
    );

    const renderRecommendation = ({ item }) => (
        <Card style={styles.recCard} onPress={() => {/* Navigation or Action */}}>
            <Card.Cover source={{ uri: item.image_url || 'https://picsum.photos/200' }} style={{ height: 100 }} />
            <Card.Content style={{ padding: 10 }}>
                <Title style={{ fontSize: 14 }} numberOfLines={1}>{item.titre}</Title>
                <Badge style={{ alignSelf: 'flex-start', marginBottom: 5, backgroundColor: '#cae8ff', color: '#005bb5' }}>
                    {item.raison || "Pour vous"}
                </Badge>
                <Text style={{ fontSize: 12, color: 'gray' }} numberOfLines={2}>{item.description}</Text>
            </Card.Content>
        </Card>
    );

    const filteredServices = services.filter(s =>
        (s.nom && s.nom.toLowerCase().includes(search.toLowerCase())) ||
        (s.description && s.description.toLowerCase().includes(search.toLowerCase()))
    );

    return (
        <View style={styles.container}>
            <ScrollView
                refreshControl={
                    <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
                }
            >
                {/* AI Recommendations Section */}
                {!loading && recommendations.length > 0 && (
                    <View style={styles.recommendationsContainer}>
                        <Title style={styles.sectionTitle}>✨ Pour Vous</Title>
                        <FlatList
                            horizontal
                            showsHorizontalScrollIndicator={false}
                            data={recommendations}
                            keyExtractor={item => item.id.toString()}
                            renderItem={renderRecommendation}
                            contentContainerStyle={{ paddingHorizontal: 10 }}
                        />
                    </View>
                )}

                <Searchbar
                    placeholder="Rechercher un service..."
                    onChangeText={setSearch}
                    value={search}
                    style={styles.searchbar}
                />

                {loading ? (
                    <ActivityIndicator style={styles.loader} />
                ) : (
                    <View style={styles.list}>
                        {filteredServices.map((item) => (
                            <View key={item.id.toString()}>
                                {renderService({ item })}
                            </View>
                        ))}
                    </View>
                )}
            </ScrollView>

            <FAB
                style={styles.fab}
                icon="plus"
                onPress={() => navigation.navigate('CreateCommande')}
                label="Nouvelle commande"
            />
        </View>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#f5f5f5',
    },
    searchbar: {
        margin: 10,
        elevation: 2,
    },
    sectionTitle: {
        marginHorizontal: 10,
        marginTop: 10,
        marginBottom: 5,
        fontSize: 18,
        fontWeight: 'bold',
        color: '#333'
    },
    recommendationsContainer: {
        marginBottom: 10,
    },
    recCard: {
        width: 180,
        marginHorizontal: 5,
        borderRadius: 8,
        overflow: 'hidden',
        elevation: 3,
    },
    list: {
        padding: 10,
        paddingBottom: 80,
    },
    card: {
        marginBottom: 15,
        borderRadius: 10,
        overflow: 'hidden',
    },
    price: {
        fontWeight: 'bold',
        color: '#6200ee',
        marginTop: 5,
    },
    loader: {
        marginTop: 50,
    },
    fab: {
        position: 'absolute',
        margin: 16,
        right: 0,
        bottom: 0,
        backgroundColor: '#6200ee',
    },
});

export default HomeScreen;
