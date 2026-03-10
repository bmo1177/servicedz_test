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
    Link,
    useToast,
    Flex,
    Image,
    Stack
} from '@chakra-ui/react';
import { useNavigate, Link as RouterLink } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { motion } from 'framer-motion';

const MotionBox = motion(Box);

export default function Login() {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loading, setLoading] = useState(false);
    const { login } = useAuth();
    const navigate = useNavigate();
    const toast = useToast();

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            await login({ email, password });
            toast({
                title: 'Connexion réussie',
                status: 'success',
                duration: 3000,
                isClosable: true,
            });
            navigate('/dashboard');
        } catch (error) {
            toast({
                title: 'Erreur',
                description: error.response?.data?.detail || 'Identifiants invalides',
                status: 'error',
                duration: 5000,
                isClosable: true,
            });
        } finally {
            setLoading(false);
        }
    };

    return (
        <Flex minH="100vh" direction={{ base: 'column', md: 'row' }} bg="white">
            {/* Left Side - Graphic/Branding */}
            <Flex 
                flex={1} 
                bg="brand.900" 
                color="white" 
                p={10} 
                direction="column" 
                justify="center"
                align="center"
                display={{ base: 'none', lg: 'flex' }}
                position="relative"
                overflow="hidden"
            >
                <Box position="absolute" top="-10%" left="-10%" w="400px" h="400px" bg="whiteAlpha.100" rounded="full" filter="blur(60px)" />
                <Box position="absolute" bottom="-10%" right="-10%" w="500px" h="500px" bg="accent.600" opacity="0.15" rounded="full" filter="blur(80px)" />
                
                <MotionBox 
                    initial={{ opacity: 0, y: 30 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.8, ease: [0.16, 1, 0.3, 1] }}
                    zIndex={1}
                    textAlign="center"
                    maxW="md"
                    className="glass-dark"
                    p={10}
                    borderRadius="3xl"
                >
                    <Heading size="3xl" mb={6} fontWeight="800" letterSpacing="tight" lineHeight="1.1">
                        Service<br/><Text as="span" color="accent.500">Platform</Text>
                    </Heading>
                    <Text fontSize="lg" maxW="sm" mx="auto" color="whiteAlpha.800" lineHeight="1.6">
                        Accédez à votre espace sécurisé et trouvez les meilleurs prestataires pour réaliser vos projets.
                    </Text>
                </MotionBox>
            </Flex>

            {/* Right Side - Form */}
            <Flex flex={{ base: 1, lg: 1.2 }} align="center" justify="center" p={{ base: 8, md: 16 }}>
                <Box w="full" maxW="md">
                    <MotionBox
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ duration: 0.6, delay: 0.2, ease: [0.16, 1, 0.3, 1] }}
                    >
                        <Stack spacing={10}>
                            <Box>
                                <Heading fontSize="3xl" mb={3} color="brand.900" letterSpacing="-0.5px">Content de vous revoir</Heading>
                                <Text color="gray.500" fontSize="lg">
                                    Veuillez entrer vos identifiants pour continuer.
                                </Text>
                            </Box>

                            <Box as="form" onSubmit={handleSubmit}>
                                <VStack spacing={6}>
                                    <FormControl id="email" isRequired>
                                        <FormLabel fontWeight="600" color="brand.900">Adresse Email</FormLabel>
                                        <Input
                                            type="email"
                                            value={email}
                                            onChange={(e) => setEmail(e.target.value)}
                                            placeholder="nom@exemple.com"
                                            size="lg"
                                            h="56px"
                                            bg="gray.50"
                                            border="1px solid"
                                            borderColor="gray.200"
                                            _hover={{ borderColor: 'gray.300' }}
                                        />
                                    </FormControl>

                                    <FormControl id="password" isRequired>
                                        <Flex justify="space-between" align="center" mb={2}>
                                            <FormLabel fontWeight="600" color="brand.900" m={0}>Mot de passe</FormLabel>
                                            <Link as={RouterLink} to="/forgot-password" color="brand.600" fontSize="sm" fontWeight="600">
                                                Oublié ?
                                            </Link>
                                        </Flex>
                                        <Input
                                            type="password"
                                            value={password}
                                            onChange={(e) => setPassword(e.target.value)}
                                            placeholder="••••••••"
                                            size="lg"
                                            h="56px"
                                            bg="gray.50"
                                            border="1px solid"
                                            borderColor="gray.200"
                                            _hover={{ borderColor: 'gray.300' }}
                                        />
                                    </FormControl>

                                    <Button
                                        type="submit"
                                        colorScheme="brand"
                                        size="xl"
                                        h="56px"
                                        fontSize="lg"
                                        w="full"
                                        isLoading={loading}
                                        mt={4}
                                    >
                                        Se connecter
                                    </Button>
                                </VStack>
                            </Box>

                            <Text align="center" color="gray.500" fontSize="md">
                                Pas encore de compte ?{' '}
                                <Link as={RouterLink} to="/register" color="brand.900" fontWeight="700" textDecoration="underline" textUnderlineOffset="4px">
                                    Créer un compte
                                </Link>
                            </Text>
                        </Stack>
                    </MotionBox>
                </Box>
            </Flex>
        </Flex>
    );
}
