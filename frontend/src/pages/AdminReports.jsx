import { useState, useEffect } from 'react';
import {
    Box,
    Heading,
    Table,
    Thead,
    Tbody,
    Tr,
    Th,
    Td,
    Badge,
    useToast,
    Flex,
    Spinner,
    Button
} from '@chakra-ui/react';
import api from '../services/api';

export default function AdminReports() {
    const [reports, setReports] = useState([]);
    const [loading, setLoading] = useState(true);
    const toast = useToast();

    const fetchReports = async () => {
        try {
            // Group 4 admin endpoint
            const response = await api.get('/admin/avis/signalements/');
            setReports(response.data);
        } catch (error) {
            toast({ title: 'Erreur', description: 'Impossible de charger les signalements', status: 'error' });
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchReports();
    }, []);

    const handleAction = async (reportId, action) => {
        try {
            await api.post(`/admin/avis/signalements/${reportId}/process/`, { action });
            toast({ title: 'Action appliquée', status: 'success' });
            fetchReports();
        } catch (error) {
            toast({ title: 'Erreur lors du traitement', status: 'error' });
        }
    };

    if (loading) return <Flex justify="center"><Spinner size="xl" /></Flex>;

    return (
        <Box>
            <Heading size="lg" mb={6}>Avis Signalés</Heading>

            <Box overflowX="auto" bg="white" shadow="sm" borderRadius="md" borderWidth="1px">
                <Table variant="simple">
                    <Thead>
                        <Tr>
                            <Th>ID</Th>
                            <Th>Motif</Th>
                            <Th>Commentaire (Avis)</Th>
                            <Th>Date</Th>
                            <Th>Statut</Th>
                            <Th>Actions</Th>
                        </Tr>
                    </Thead>
                    <Tbody>
                        {reports.length === 0 && (
                            <Tr><Td colSpan={6} textAlign="center">Aucun signalement à traiter.</Td></Tr>
                        )}
                        {reports.map(r => (
                            <Tr key={r.id}>
                                <Td>{r.id}</Td>
                                <Td fontWeight="medium">{r.motif}</Td>
                                <Td maxW="300px" isTruncated>{r.avis?.commentaire || 'N/A'}</Td>
                                <Td>{new Date(r.date_signalement).toLocaleDateString()}</Td>
                                <Td>
                                    <Badge colorScheme={r.traite ? 'green' : 'red'}>
                                        {r.traite ? 'Traité' : 'En attente'}
                                    </Badge>
                                </Td>
                                <Td>
                                    {!r.traite && (
                                        <Flex gap={2}>
                                            <Button size="sm" colorScheme="red" onClick={() => handleAction(r.id, 'delete_review')}>
                                                Supprimer Avis
                                            </Button>
                                            <Button size="sm" colorScheme="gray" onClick={() => handleAction(r.id, 'dismiss')}>
                                                Ignorer
                                            </Button>
                                        </Flex>
                                    )}
                                    {r.traite && <Text fontSize="sm" color="gray.500">Déjà géré</Text>}
                                </Td>
                            </Tr>
                        ))}
                    </Tbody>
                </Table>
            </Box>
        </Box>
    );
}
