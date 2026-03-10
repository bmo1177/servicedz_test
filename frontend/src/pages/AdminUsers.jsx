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
    Button,
    useToast,
    Flex,
    Spinner,
    IconButton
} from '@chakra-ui/react';
import { FiCheckCircle, FiXCircle } from 'react-icons/fi';
import api from '../services/api';

export default function AdminUsers() {
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);
    const toast = useToast();

    const fetchUsers = async () => {
        try {
            // Group 1 admin endpoint
            const response = await api.get('/admin/users/');
            setUsers(response.data);
        } catch (error) {
            toast({ title: 'Erreur', description: 'Action non autorisée', status: 'error' });
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchUsers();
    }, []);

    const handleToggleActive = async (userId, currentStatus) => {
        try {
            await api.patch(`/admin/users/${userId}/`, { is_active: !currentStatus });
            toast({ title: 'Statut modifié', status: 'success' });
            fetchUsers();
        } catch (error) {
            toast({ title: 'Erreur', status: 'error' });
        }
    };

    if (loading) return <Flex justify="center"><Spinner size="xl" /></Flex>;

    return (
        <Box>
            <Heading size="lg" mb={6}>Gestion des Utilisateurs</Heading>
            <Box overflowX="auto" bg="white" shadow="sm" borderRadius="md" borderWidth="1px">
                <Table variant="simple">
                    <Thead>
                        <Tr>
                            <Th>ID</Th>
                            <Th>Nom d'utilisateur</Th>
                            <Th>Email</Th>
                            <Th>Rôle</Th>
                            <Th>Statut</Th>
                            <Th>Actions</Th>
                        </Tr>
                    </Thead>
                    <Tbody>
                        {users.map(u => (
                            <Tr key={u.id}>
                                <Td>{u.id}</Td>
                                <Td fontWeight="medium">{u.username}</Td>
                                <Td>{u.email}</Td>
                                <Td><Badge>{u.role}</Badge></Td>
                                <Td>
                                    {u.is_active ?
                                        <Badge colorScheme="green">Actif</Badge> :
                                        <Badge colorScheme="red">Banni / Inactif</Badge>
                                    }
                                </Td>
                                <Td>
                                    <Button
                                        size="sm"
                                        colorScheme={u.is_active ? 'red' : 'green'}
                                        onClick={() => handleToggleActive(u.id, u.is_active)}
                                    >
                                        {u.is_active ? 'Bannir' : 'Activer'}
                                    </Button>
                                </Td>
                            </Tr>
                        ))}
                    </Tbody>
                </Table>
            </Box>
        </Box>
    );
}
