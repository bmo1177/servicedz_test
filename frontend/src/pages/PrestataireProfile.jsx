import { useState, useEffect } from 'react';
import {
    Box,
    Heading,
    Text,
    VStack,
    FormControl,
    FormLabel,
    Input,
    Textarea,
    Button,
    useToast,
    Badge,
    HStack,
    Spinner,
    Flex
} from '@chakra-ui/react';
import api from '../services/api';
import { useAuth } from '../context/AuthContext';

export default function PrestataireProfile() {
    const { user } = useAuth();
    const [profile, setProfile] = useState({
        bio: '',
        experience_annees: 0,
        certifications: '',
        adresse: '',
        telephone: ''
    });
    const [status, setStatus] = useState('En attente');
    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const toast = useToast();

    useEffect(() => {
        const fetchProfile = async () => {
            try {
                const response = await api.get('/prestataires/me/');
                setProfile(response.data);
                setStatus(response.data.statut_verification || 'En attente');
            } catch (error) {
                // Handle case where profile might not exist yet
            } finally {
                setLoading(false);
            }
        };
        fetchProfile();
    }, []);

    const handleChange = (e) => {
        const { name, value } = e.target;
        setProfile(prev => ({ ...prev, [name]: value }));
    };

    const handleSave = async (e) => {
        e.preventDefault();
        setSaving(true);
        try {
            await api.put('/prestataires/me/', profile);
            toast({ title: 'Profil mis à jour', status: 'success' });
        } catch (error) {
            toast({ title: 'Erreur', description: 'Impossible de mettre à jour le profil', status: 'error' });
        } finally {
            setSaving(false);
        }
    };

    if (loading) return <Flex justify="center"><Spinner size="xl" /></Flex>;

    return (
        <Box maxW="container.md" mx="auto">
            <Flex justify="space-between" align="center" mb={6}>
                <Heading size="lg">Mon Profil Prestataire</Heading>
                <Badge
                    colorScheme={status === 'Verifié' ? 'green' : status === 'Rejeté' ? 'red' : 'yellow'}
                    fontSize="md"
                    p={2}
                    borderRadius="md"
                >
                    {status}
                </Badge>
            </Flex>

            <Box as="form" onSubmit={handleSave} bg="white" p={6} shadow="sm" borderRadius="md" borderWidth="1px">
                <VStack spacing={4} align="stretch">
                    <FormControl id="bio">
                        <FormLabel>Biographie / Présentation</FormLabel>
                        <Textarea name="bio" value={profile.bio || ''} onChange={handleChange} rows={4} />
                    </FormControl>

                    <HStack spacing={4}>
                        <FormControl id="experience_annees">
                            <FormLabel>Années d'expérience</FormLabel>
                            <Input type="number" name="experience_annees" value={profile.experience_annees || ''} onChange={handleChange} min={0} />
                        </FormControl>

                        <FormControl id="telephone">
                            <FormLabel>Téléphone</FormLabel>
                            <Input type="tel" name="telephone" value={profile.telephone || ''} onChange={handleChange} />
                        </FormControl>
                    </HStack>

                    <FormControl id="adresse">
                        <FormLabel>Adresse professionnelle</FormLabel>
                        <Input type="text" name="adresse" value={profile.adresse || ''} onChange={handleChange} />
                    </FormControl>

                    <FormControl id="certifications">
                        <FormLabel>Certifications (séparées par des virgules)</FormLabel>
                        <Input type="text" name="certifications" value={profile.certifications || ''} onChange={handleChange} />
                    </FormControl>

                    <Button type="submit" colorScheme="blue" isLoading={saving} alignSelf="flex-start" mt={4}>
                        Sauvegarder les modifications
                    </Button>
                </VStack>
            </Box>
        </Box>
    );
}
