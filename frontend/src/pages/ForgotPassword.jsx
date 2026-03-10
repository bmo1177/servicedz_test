import { useState } from 'react';
import {
    Box,
    Button,
    FormControl,
    FormLabel,
    Input,
    VStack,
    Heading,
    Text,
    useToast,
    Container,
} from '@chakra-ui/react';
import api from '../services/api';

export default function ForgotPassword() {
    const [email, setEmail] = useState('');
    const [loading, setLoading] = useState(false);
    const toast = useToast();

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            await api.post('/auth/password-reset/', { email });
            toast({
                title: 'Email envoyé',
                description: 'Vérifiez votre boîte de réception pour réinitialiser votre mot de passe.',
                status: 'success',
                duration: 5000,
                isClosable: true,
            });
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
                    <Heading size="md">Réinitialiser votre mot de passe</Heading>
                    <Text align="center" color="muted">
                        Saisissez votre adresse email et nous vous enverrons un lien pour réinitialiser votre mot de passe.
                    </Text>

                    <Box as="form" w="full" onSubmit={handleSubmit}>
                        <VStack spacing="5">
                            <FormControl id="email" isRequired>
                                <FormLabel>Adresse Email</FormLabel>
                                <Input
                                    type="email"
                                    value={email}
                                    onChange={(e) => setEmail(e.target.value)}
                                    placeholder="nom@exemple.com"
                                />
                            </FormControl>

                            <Button type="submit" colorScheme="blue" w="full" isLoading={loading}>
                                Envoyer le lien
                            </Button>
                        </VStack>
                    </Box>
                </VStack>
            </Box>
        </Container>
    );
}
