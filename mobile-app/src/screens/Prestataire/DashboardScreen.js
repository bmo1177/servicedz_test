import React, { useEffect, useState } from 'react';
import { View, StyleSheet, ScrollView, RefreshControl } from 'react-native';
import { Card, Title, Paragraph, Surface, Text, List, IconButton } from 'react-native-paper';
import api from '../../services/api';

const DashboardScreen = ({ navigation }) => {
    const [stats, setStats] = useState({ active_jobs: 0, total_earned: 0, rating: 0 });
    const [recentJobs, setRecentJobs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [refreshing, setRefreshing] = useState(false);

    const fetchDashboardData = async () => {
        try {
            const statsRes = await api.get('/prestataire/stats/'); // Adjust endpoint
            const jobsRes = await api.get('/commandes/incoming/?limit=3'); // Adjust endpoint
            setStats(statsRes.data);
            setRecentJobs(jobsRes.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
            setRefreshing(false);
        }
    };

    useEffect(() => {
        fetchDashboardData();
    }, []);

    const onRefresh = () => {
        setRefreshing(true);
        fetchDashboardData();
    };

    return (
        <ScrollView
            style={styles.container}
            refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} />}
        >
            <View style={styles.statsContainer}>
                <Surface style={styles.statCard} elevation={2}>
                    <IconButton icon="briefcase-check" size={30} color="#6200ee" />
                    <Title>{stats.active_jobs}</Title>
                    <Text>Jobs Actifs</Text>
                </Surface>
                <Surface style={styles.statCard} elevation={2}>
                    <IconButton icon="cash" size={30} color="#4caf50" />
                    <Title>{stats.total_earned} DZD</Title>
                    <Text>Revenus</Text>
                </Surface>
                <Surface style={styles.statCard} elevation={2}>
                    <IconButton icon="star" size={30} color="#fbc02d" />
                    <Title>{stats.rating}</Title>
                    <Text>Note</Text>
                </Surface>
            </View>

            <Title style={styles.sectionTitle}>Jobs Récents</Title>
            {recentJobs.map(job => (
                <Card key={job.id} style={styles.jobCard} onPress={() => navigation.navigate('Jobs')}>
                    <Card.Title
                        title={`Nouveau Job #${job.id}`}
                        subtitle={job.demandeur_name}
                        left={(props) => <List.Icon {...props} icon="bell" color="#6200ee" />}
                    />
                    <Card.Content>
                        <Paragraph numberOfLines={1}>{job.description}</Paragraph>
                    </Card.Content>
                </Card>
            ))}

            <Button mode="contained" onPress={() => navigation.navigate('Services')} style={styles.actionButton}>
                Gérer mes services
            </Button>
        </ScrollView>
    );
};

// Helper for button since I didn't import it
const Button = ({ children, ...props }) => {
    const { Button: PaperButton } = require('react-native-paper');
    return <PaperButton {...props}>{children}</PaperButton>;
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#f5f5f5',
        padding: 15,
    },
    statsContainer: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        marginBottom: 25,
    },
    statCard: {
        flex: 0.31,
        padding: 10,
        alignItems: 'center',
        borderRadius: 15,
        backgroundColor: 'white',
    },
    sectionTitle: {
        fontSize: 20,
        marginBottom: 10,
    },
    jobCard: {
        marginBottom: 10,
        borderRadius: 12,
    },
    actionButton: {
        marginTop: 20,
        borderRadius: 10,
    },
});

export default DashboardScreen;
