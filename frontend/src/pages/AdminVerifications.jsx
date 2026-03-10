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
    IconButton
} from '@chakra-ui/react';
import { FiCheck, FiX } from 'react-icons/fi';
import api from '../services/api';

export default function AdminVerifications() {
    const [prestataires, setPrestataires] = useState([]);
    const [loading, setLoading] = useState(true);
    const toast = useToast();

    const fetchPending = async () => {
        try {
            // Group 2 admin endpoint
            const response = await api.get('/admin/prestataires/pending/');
            setPrestataires(response.data);
        } catch (error) {
            toast({ title: 'Erreur de chargement', status: 'error' });
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchPending();
    }, []);

    const handleVerify = async (id, status) => {
        try {
            await api.put(`/admin/prestataires/${id}/verify/`, { statut: status });
            toast({ title: `Statut mis à jour : ${status}`, status: 'success' });
            fetchPending();
        } catch (error) {
            toast({ title: 'Erreur', status: 'error' });
        }
    };

    if (loading) return <Flex justify="center"><Spinner size="xl" /></Flex>;

    return (
        <Box>
            <Heading size="lg" mb={6}>Vérification des Prestataires</Heading>

            <Box overflowX="auto" bg="white" shadow="sm" borderRadius="md" borderWidth="1px">
                <Table variant="simple">
                    <Thead>
                        <Tr>
                            <Th>ID</Th>
                            <Th>Utilisateur</Th>
                            <Th>Certifications</Th>
                            <Th>Expérience</Th>
                            <Th>Statut Actuel</Th>
                            <Th>Actions</Th>
                        </Tr>
                    </Thead>
                    <Tbody>
                        {prestataires.length === 0 && (
                            <Tr><Td colSpan={6} textAlign="center">Aucune demande en attente.</Td></Tr>
                        )}
                        {prestataires.map(p => (
                            <Tr key={p.id}>
                                <Td>{p.id}</Td>
                                <Td fontWeight="medium">{p.utilisateur?.username || p.user_id}</Td>
                                <Td>{p.certifications || 'Aucune'}</Td>
                                <Td>{p.experience_annees} ans</Td>
                                <Td><Badge colorScheme="yellow">{p.statut_verification}</Badge></Td>
                                <Td>
                                    <Flex gap={2}>
                                        <IconButton
                                            icon={<FiCheck />}
                                            colorScheme="green"
                                            onClick={() => handleVerify(p.id, 'Verifié')}
                                            aria-label="Approuver"
                                        />
                                        <IconButton
                                            icon={<FiX />}
                                            colorScheme="red"
                                            onClick={() => handleVerify(p.id, 'Rejeté')}
                                            aria-label="Rejeter"
                                        />
                                    </Flex>
                                </Td>
                            </Tr>
                        ))}
                    </Tbody>
                </Table>
            </Box>
        </Box>
    );
}
