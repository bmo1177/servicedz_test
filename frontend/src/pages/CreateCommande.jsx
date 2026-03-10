import { useState } from 'react';
import {
    Box,
    Button,
    FormControl,
    FormLabel,
    Input,
    Textarea,
    VStack,
    Heading,
    useToast,
    NumberInput,
    NumberInputField,
} from '@chakra-ui/react';
import api from '../services/api';
import { useNavigate } from 'react-router-dom';

export default function CreateCommande() {
    const [formData, setFormData] = useState({
        titre: '',
        description: '',
        budget: '',
        date_execution: '',
    });
    const [loading, setLoading] = useState(false);
    const toast = useToast();
    const navigate = useNavigate();

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData((prev) => ({ ...prev, [name]: value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            await api.post('/commandes/', formData);
            toast({
                title: 'Commande créée',
                status: 'success',
                duration: 3000,
                isClosable: true,
            });
            navigate('/dashboard/commandes');
        } catch (error) {
            toast({
                title: 'Erreur',
                description: error.response?.data?.detail || 'Une erreur est survenue.',
                status: 'error',
                duration: 5000,
                isClosable: true,
            });
        } finally {
            setLoading(false);
        }
    };

    return (
        <Box maxW="container.md" mx="auto" pt="4">
            <Heading size="lg" mb={6}>Publier une nouvelle commande</Heading>

            <Box as="form" onSubmit={handleSubmit} bg="white" p="6" borderRadius="md" borderWidth="1px">
                <VStack spacing={5} align="stretch">
                    <FormControl id="titre" isRequired>
                        <FormLabel>Titre de la commande</FormLabel>
                        <Input name="titre" value={formData.titre} onChange={handleChange} placeholder="Ex: Réparation de plomberie" />
                    </FormControl>

                    <FormControl id="description" isRequired>
                        <FormLabel>Description détaillée</FormLabel>
                        <Textarea
                            name="description"
                            value={formData.description}
                            onChange={handleChange}
                            placeholder="Décrivez votre besoin en détail..."
                            rows={5}
                        />
                    </FormControl>

                    <FormControl id="budget" isRequired>
                        <FormLabel>Budget estimé (DZD)</FormLabel>
                        <NumberInput min={0}>
                            <NumberInputField name="budget" value={formData.budget} onChange={handleChange} placeholder="Ex: 5000" />
                        </NumberInput>
                    </FormControl>

                    <FormControl id="date_execution" isRequired>
                        <FormLabel>Date d'exécution souhaitée</FormLabel>
                        <Input type="date" name="date_execution" value={formData.date_execution} onChange={handleChange} />
                    </FormControl>

                    <Button type="submit" colorScheme="blue" size="lg" isLoading={loading}>
                        Publier la commande
                    </Button>
                </VStack>
            </Box>
        </Box>
    );
}
