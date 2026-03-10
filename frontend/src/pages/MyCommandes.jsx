import { useState, useEffect } from 'react';
import {
    Box,
    Heading,
    Text,
    VStack,
    HStack,
    Badge,
    Spinner,
    Button,
    useToast,
    Flex
} from '@chakra-ui/react';
import api from '../services/api';
import { Link as RouterLink } from 'react-router-dom';

export default function MyCommandes() {
    const [commandes, setCommandes] = useState([]);
    const [loading, setLoading] = useState(true);
    const toast = useToast();

    useEffect(() => {
        const fetchCommandes = async () => {
            try {
                const response = await api.get('/commandes/');
                setCommandes(response.data);
            } catch (error) {
                toast({
                    title: 'Erreur',
                    description: "Impossible de charger les commandes.",
                    status: 'error',
                    duration: 3000,
                });
            } finally {
                setLoading(false);
            }
        };

        fetchCommandes();
    }, [toast]);

    if (loading) return <Flex justify="center" p={10}><Spinner size="xl" /></Flex>;

    return (
        <Box>
            <Flex justify="space-between" align="center" mb={6}>
                <Heading size="lg">Mes Commandes</Heading>
                <Button as={RouterLink} to="/dashboard/commandes/new" colorScheme="blue">
                    Nouvelle Commande
                </Button>
            </Flex>

            {commandes.length === 0 ? (
                <Text color="gray.500">Aucune commande trouvée.</Text>
            ) : (
                <VStack spacing={4} align="stretch">
                    {commandes.map((cmd) => (
                        <Box key={cmd.id} p={5} shadow="md" borderWidth="1px" borderRadius="md" _hover={{ shadow: 'lg' }}>
                            <Flex justify="space-between" align="start">
                                <Box>
                                    <Heading fontSize="xl">{cmd.titre}</Heading>
                                    <Text mt={2} color="gray.600" noOfLines={2}>{cmd.description}</Text>
                                </Box>
                                <Badge colorScheme={cmd.statut === 'Terminé' ? 'green' : cmd.statut === 'En cours' ? 'blue' : 'yellow'}>
                                    {cmd.statut || 'Ouvert'}
                                </Badge>
                            </Flex>
                            <HStack mt={4} justify="space-between">
                                <Text fontWeight="bold">{cmd.budget} DZD</Text>
                                <Button as={RouterLink} to={`/dashboard/commandes/${cmd.id}`} size="sm" variant="outline" colorScheme="blue">
                                    Voir détails
                                </Button>
                            </HStack>
                        </Box>
                    ))}
                </VStack>
            )}
        </Box>
    );
}
