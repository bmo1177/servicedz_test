import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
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
    Divider,
    Stack,
    Textarea
} from '@chakra-ui/react';
import api from '../services/api';
import { useAuth } from '../context/AuthContext';

export default function CommandeDetails() {
    const { id } = useParams();
    const [commande, setCommande] = useState(null);
    const [propositions, setPropositions] = useState([]);
    const [loading, setLoading] = useState(true);
    const { user } = useAuth();
    const toast = useToast();
    const navigate = useNavigate();

    // For review
    const [reviewScore, setReviewScore] = useState(5);
    const [reviewComment, setReviewComment] = useState('');
    const [isSubmittingReview, setIsSubmittingReview] = useState(false);

    useEffect(() => {
        const fetchDetails = async () => {
            try {
                const [cmdRes, propRes] = await Promise.all([
                    api.get(`/commandes/${id}/`),
                    api.get(`/commandes/${id}/propositions/`).catch(() => ({ data: [] })) // some API might not have this, handle gracefully
                ]);
                setCommande(cmdRes.data);
                setPropositions(propRes.data);
            } catch (error) {
                toast({
                    title: 'Erreur',
                    description: "Impossible de charger les détails de la commande.",
                    status: 'error',
                    duration: 3000,
                });
                navigate('/dashboard/commandes');
            } finally {
                setLoading(false);
            }
        };

        fetchDetails();
    }, [id, toast, navigate]);

    const handleAcceptProposition = async (propositionId) => {
        try {
            await api.patch(`/commandes/propositions/${propositionId}/`, { statut: 'Acceptée' });
            toast({ title: 'Proposition acceptée', status: 'success' });
            // Refresh
            const cmdRes = await api.get(`/commandes/${id}/`);
            setCommande(cmdRes.data);
        } catch (error) {
            toast({ title: 'Erreur', status: 'error' });
        }
    };

    const handleReviewSubmit = async () => {
        setIsSubmittingReview(true);
        try {
            await api.post('/avis/', {
                commande: id,
                evaluation: reviewScore,
                commentaire: reviewComment,
                prestataire: commande.prestataire_id // assuming the backend needs this or derives it
            });
            toast({ title: 'Avis ajouté', status: 'success' });
            setReviewComment('');
        } catch (error) {
            toast({ title: 'Erreur', status: 'error' });
        } finally {
            setIsSubmittingReview(false);
        }
    };

    if (loading) return <Box p={10} textAlign="center"><Spinner size="xl" /></Box>;
    if (!commande) return <Text>Commande introuvable.</Text>;

    return (
        <Box maxW="container.md" mx="auto">
            <Heading size="lg" mb={2}>{commande.titre}</Heading>
            <HStack mb={4}>
                <Badge colorScheme={commande.statut === 'Terminé' ? 'green' : 'blue'}>
                    {commande.statut || 'En cours'}
                </Badge>
                <Text fontWeight="bold">{commande.budget} DZD</Text>
            </HStack>
            <Text color="gray.700" mb={6}>{commande.description}</Text>
            <Text fontSize="sm" color="gray.500">
                Date souhaitée: {commande.date_execution || 'Non spécifiée'}
            </Text>

            <Divider my={8} />

            <Heading size="md" mb={4}>Propositions reçues</Heading>
            {propositions.length === 0 ? (
                <Text color="gray.500">Aucune proposition pour le moment.</Text>
            ) : (
                <VStack align="stretch" spacing={4}>
                    {propositions.map(prop => (
                        <Box key={prop.id} p={4} borderWidth="1px" borderRadius="md" shadow="sm">
                            <HStack justify="space-between">
                                <Box>
                                    <Text fontWeight="bold">Prestataire: {prop.prestataire_nom}</Text>
                                    <Text>{prop.message}</Text>
                                    <Text fontWeight="semibold" mt={2}>Prix proposé: {prop.prix_propose} DZD</Text>
                                </Box>
                                {commande.statut !== 'Terminé' && user?.role === 'Demandeur' && prop.statut !== 'Acceptée' && (
                                    <Button colorScheme="green" size="sm" onClick={() => handleAcceptProposition(prop.id)}>
                                        Accepter
                                    </Button>
                                )}
                                {prop.statut === 'Acceptée' && <Badge colorScheme="green">Acceptée</Badge>}
                            </HStack>
                        </Box>
                    ))}
                </VStack>
            )}

            {commande.statut === 'Terminé' && user?.role === 'Demandeur' && (
                <>
                    <Divider my={8} />
                    <Heading size="md" mb={4}>Laisser un avis (Group 4)</Heading>
                    <VStack align="stretch" spacing={3}>
                        <HStack>
                            <Text>Note (/5) :</Text>
                            {[1, 2, 3, 4, 5].map(star => (
                                <Button key={star} size="sm" onClick={() => setReviewScore(star)} colorScheme={reviewScore >= star ? 'yellow' : 'gray'}>
                                    ★
                                </Button>
                            ))}
                        </HStack>
                        <Textarea
                            placeholder="Votre avis sur ce prestataire..."
                            value={reviewComment}
                            onChange={(e) => setReviewComment(e.target.value)}
                        />
                        <Button colorScheme="blue" isLoading={isSubmittingReview} onClick={handleReviewSubmit}>
                            Soumettre l'avis
                        </Button>
                    </VStack>
                </>
            )}
        </Box>
    );
}
