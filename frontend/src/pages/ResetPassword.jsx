import { useState } from 'react';
import {
    Box,
    Button,
    FormControl,
    FormLabel,
    Input,
    VStack,
    Heading,
    useToast,
    Container,
} from '@chakra-ui/react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import api from '../services/api';

export default function ResetPassword() {
    const [password, setPassword] = useState('');
    const [confirmPassword, setConfirmPassword] = useState('');
    const [loading, setLoading] = useState(false);
    const toast = useToast();
    const navigate = useNavigate();
    const [searchParams] = useSearchParams();
    const token = searchParams.get('token');

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (password !== confirmPassword) {
            return toast({
                title: 'Erreur',
                description: 'Les mots de passe ne correspondent pas.',
                status: 'error',
                duration: 3000,
                isClosable: true,
            });
        }

        if (!token) {
            return toast({
                title: 'Token manquant',
                description: 'Lien de réinitialisation invalide.',
                status: 'error',
                duration: 3000,
                isClosable: true,
            });
        }

        setLoading(true);
        try {
            await api.post('/auth/password-reset/confirm/', { token, new_password: password });
            toast({
                title: 'Succès',
                description: 'Votre mot de passe a été modifié. Vous pouvez vous connecter.',
                status: 'success',
                duration: 5000,
                isClosable: true,
            });
            navigate('/login');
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
        <Container maxW="lg" py="24">
            <Box py="8" px="10" bg="white" boxShadow="md" borderRadius="xl">
                <VStack spacing="8">
                    <Heading size="md">Nouveau mot de passe</Heading>

                    <Box as="form" w="full" onSubmit={handleSubmit}>
                        <VStack spacing="5">
                            <FormControl id="password" isRequired>
                                <FormLabel>Nouveau mot de passe</FormLabel>
                                <Input
                                    type="password"
                                    value={password}
                                    onChange={(e) => setPassword(e.target.value)}
                                    placeholder="********"
                                />
                            </FormControl>

                            <FormControl id="confirmPassword" isRequired>
                                <FormLabel>Confirmer le mot de passe</FormLabel>
                                <Input
                                    type="password"
                                    value={confirmPassword}
                                    onChange={(e) => setConfirmPassword(e.target.value)}
                                    placeholder="********"
                                />
                            </FormControl>

                            <Button type="submit" colorScheme="blue" w="full" isLoading={loading}>
                                Modifier le mot de passe
                            </Button>
                        </VStack>
                    </Box>
                </VStack>
            </Box>
        </Container>
    );
}
