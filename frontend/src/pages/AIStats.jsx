import { useState, useEffect } from 'react';
import {
    Box,
    Heading,
    SimpleGrid,
    Stat,
    StatLabel,
    StatNumber,
    StatHelpText,
    Spinner,
    Alert,
    AlertIcon,
    Text,
    Card,
    CardHeader,
    CardBody,
    Divider,
    Progress
} from '@chakra-ui/react';
import api from '../services/api';

export default function AIStats() {
    const [stats, setStats] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        const fetchStats = async () => {
            try {
                // Requires Admin Token
                const response = await api.get('/ai/stats/');
                setStats(response.data);
            } catch (err) {
                setError('Impossible de charger les statistiques IA. Vérifiez vos permissions.');
            } finally {
                setLoading(false);
            }
        };

        fetchStats();
    }, []);

    if (loading) return <Box textAlign="center" py={10}><Spinner size="xl" /></Box>;
    if (error) return <Alert status="error"><AlertIcon />{error}</Alert>;
    if (!stats) return null;

    return (
        <Box>
            <Heading size="lg" mb={6}>Tableau de bord IA & Recommandations</Heading>
            
            <SimpleGrid columns={{ base: 1, md: 3 }} spacing={6} mb={8}>
                <Card>
                    <CardBody>
                        <Stat>
                            <StatLabel>Recommandations en Cache</StatLabel>
                            <StatNumber>{stats.total_recommendations}</StatNumber>
                            <StatHelpText>Utilisateurs ciblés: {stats.unique_users_with_recommendations}</StatHelpText>
                        </Stat>
                    </CardBody>
                </Card>

                <Card>
                    <CardBody>
                        <Stat>
                            <StatLabel>Machine Learning Cache</StatLabel>
                            <StatNumber>{stats.ml_cache_entries}</StatNumber>
                            <StatHelpText>Inférences conservées</StatHelpText>
                        </Stat>
                    </CardBody>
                </Card>

                <Card>
                    <CardBody>
                        <Stat>
                            <StatLabel>Taux de Clic (Recommandations)</StatLabel>
                            <StatNumber>
                                {stats.total_recommendations > 0 
                                    ? ((stats.clicked_recommendations / stats.total_recommendations) * 100).toFixed(1) 
                                    : 0}%
                            </StatNumber>
                            <StatHelpText>{stats.clicked_recommendations} clics enregistrés</StatHelpText>
                        </Stat>
                        <Progress 
                            mt={2} 
                            value={stats.total_recommendations > 0 ? (stats.clicked_recommendations / stats.total_recommendations) * 100 : 0} 
                            colorScheme="green" 
                            size="sm" 
                            borderRadius="md"
                        />
                    </CardBody>
                </Card>
            </SimpleGrid>

            {stats.ml_models_status && stats.ml_models_status.length > 0 && (
                <Box>
                    <Heading size="md" mb={4}>État des Modèles ML</Heading>
                    <SimpleGrid columns={{ base: 1, md: 2 }} spacing={6}>
                        {stats.ml_models_status.map((model, idx) => (
                            <Card key={idx} variant="outline">
                                <CardHeader pb={0}>
                                    <Heading size="sm" textTransform="uppercase">{model.model_name}</Heading>
                                </CardHeader>
                                <CardBody>
                                    <Text><strong>Précision (Test Score):</strong> {model.test_score ? `${(model.test_score * 100).toFixed(2)}%` : 'N/A'}</Text>
                                    <Text><strong>Total Échantillons d'Entraînement:</strong> {model.training_samples}</Text>
                                    <Divider my={3} />
                                    <Text fontSize="xs" color="gray.500">Dernier Entraînement: {new Date(model.last_trained).toLocaleString()}</Text>
                                </CardBody>
                            </Card>
                        ))}
                    </SimpleGrid>
                </Box>
            )}
        </Box>
    );
}
