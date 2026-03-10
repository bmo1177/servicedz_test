import { useState, useEffect } from 'react';
import {
    Box,
    Heading,
    Text,
    VStack,
    HStack,
    Button,
    useToast,
    Flex,
    Spinner,
    Badge,
    Input,
    Textarea,
    Collapse
} from '@chakra-ui/react';
import api from '../services/api';

export default function PrestataireJobs() {
    const [jobs, setJobs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [selectedJobId, setSelectedJobId] = useState(null);
    const [proposal, setProposal] = useState({ prix_propose: '', message: '' });
    const toast = useToast();

    useEffect(() => {
        const fetchJobs = async () => {
            try {
                // Assume API allows sending relevant jobs to prestataires (e.g., status Ouvert)
                const response = await api.get('/commandes/?statut=Ouvert');
                setJobs(response.data);
            } catch (error) {
                toast({ title: 'Erreur', description: 'Impossible de charger les offres.', status: 'error' });
            } finally {
                setLoading(false);
            }
        };
        fetchJobs();
    }, [toast]);

    const handleSendProposal = async (jobId) => {
        try {
            await api.post(`/commandes/${jobId}/propositions/`, proposal);
            toast({ title: 'Proposition envoyée avec succès', status: 'success' });
            setSelectedJobId(null);
            setProposal({ prix_propose: '', message: '' });
        } catch (error) {
            toast({ title: 'Erreur', description: 'Erreur lors de l\'envoi de la proposition.', status: 'error' });
        }
    };

    if (loading) return <Flex justify="center"><Spinner size="xl" /></Flex>;

    return (
        <Box>
            <Heading size="lg" mb={6}>Offres Disponibles (Jobs)</Heading>

            {jobs.length === 0 ? (
                <Text color="gray.500">Aucune nouvelle offre pour le moment.</Text>
            ) : (
                <VStack spacing={4} align="stretch">
                    {jobs.map(job => (
                        <Box key={job.id} p={5} shadow="md" borderWidth="1px" borderRadius="md" bg="white">
                            <Flex justify="space-between" align="start">
                                <Box>
                                    <Heading size="md">{job.titre}</Heading>
                                    <Text mt={2} color="gray.600">{job.description}</Text>
                                    <HStack mt={3}>
                                        <Badge colorScheme="purple">Budget: {job.budget} DZD</Badge>
                                        <Badge colorScheme="gray">Date: {job.date_execution || 'Flexible'}</Badge>
                                    </HStack>
                                </Box>
                                <Button
                                    colorScheme="blue"
                                    onClick={() => setSelectedJobId(selectedJobId === job.id ? null : job.id)}
                                >
                                    Faire une offre
                                </Button>
                            </Flex>

                            <Collapse in={selectedJobId === job.id} animateOpacity>
                                <Box mt={4} p={4} bg="gray.50" borderRadius="md" borderWidth="1px">
                                    <VStack spacing={3} align="stretch">
                                        <Input
                                            placeholder="Votre prix proposé (DZD)"
                                            type="number"
                                            value={proposal.prix_propose}
                                            onChange={(e) => setProposal({ ...proposal, prix_propose: e.target.value })}
                                        />
                                        <Textarea
                                            placeholder="Votre message au client..."
                                            value={proposal.message}
                                            onChange={(e) => setProposal({ ...proposal, message: e.target.value })}
                                        />
                                        <Button colorScheme="green" alignSelf="flex-end" onClick={() => handleSendProposal(job.id)}>
                                            Envoyer la proposition
                                        </Button>
                                    </VStack>
                                </Box>
                            </Collapse>
                        </Box>
                    ))}
                </VStack>
            )}
        </Box>
    );
}
