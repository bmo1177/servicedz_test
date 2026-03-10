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
    Select,
    Flex,
    Stack,
    HStack
} from '@chakra-ui/react';
import { useNavigate, Link as RouterLink } from 'react-router-dom';
import api from '../services/api';
import { motion } from 'framer-motion';

const MotionBox = motion(Box);

export default function Register() {
    const [formData, setFormData] = useState({
        nom: '',
        prenom: '',
        email: '',
        password: '',
        telephone: '',
        role: 'customer'
    });
    const [loading, setLoading] = useState(false);
    const navigate = useNavigate();
    const toast = useToast();

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        try {
            await api.post('/auth/register/', formData);
            toast({
                title: 'Inscription réussie',
                description: 'Vous pouvez maintenant vous connecter.',
                status: 'success',
                duration: 4000,
                isClosable: true,
                position: 'top',
            });
            navigate('/login');
        } catch (error) {
            toast({
                title: 'Erreur d\'inscription',
                description: error.response?.data?.detail || 'Vérifiez vos informations.',
                status: 'error',
                duration: 5000,
                isClosable: true,
                position: 'top',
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
                {/* Decorative Elements */}
                <Box position="absolute" top="20%" right="-10%" w="300px" h="300px" bg="whiteAlpha.100" rounded="full" filter="blur(40px)" />
                <Box position="absolute" bottom="0" left="-20%" w="600px" h="600px" bg="accent.500" opacity="0.1" rounded="full" filter="blur(80px)" />
                
                <MotionBox 
                    initial={{ opacity: 0, scale: 0.95 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ duration: 0.8, ease: [0.16, 1, 0.3, 1] }}
                    zIndex={1}
                    color="white"
                    maxW="lg"
                    className="glass-dark"
                    p={10}
                    borderRadius="3xl"
                >
                    <Heading size="2xl" mb={6} fontWeight="800" lineHeight="1.1" letterSpacing="-0.5px">
                        Rejoignez la <Text as="span" color="accent.500">référence</Text> des services locaux.
                    </Heading>
                    <Text fontSize="lg" opacity={0.8} mb={10} lineHeight="1.6">
                        Que vous cherchiez un service ou proposiez votre expertise, notre plateforme est conçue pour l'excellence.
                    </Text>
                    
                    <Stack spacing={5}>
                        <Flex align="center" gap={4}>
                            <Box w={10} h={10} rounded="full" bg="whiteAlpha.100" display="flex" alignItems="center" justifyContent="center" color="accent.500" fontSize="xl" fontWeight="bold">✓</Box>
                            <Text fontSize="lg" fontWeight="500">Création de compte 100% gratuite</Text>
                        </Flex>
                        <Flex align="center" gap={4}>
                            <Box w={10} h={10} rounded="full" bg="whiteAlpha.100" display="flex" alignItems="center" justifyContent="center" color="accent.500" fontSize="xl" fontWeight="bold">✓</Box>
                            <Text fontSize="lg" fontWeight="500">Mise en relation intelligente par IA</Text>
                        </Flex>
                        <Flex align="center" gap={4}>
                            <Box w={10} h={10} rounded="full" bg="whiteAlpha.100" display="flex" alignItems="center" justifyContent="center" color="accent.500" fontSize="xl" fontWeight="bold">✓</Box>
                            <Text fontSize="lg" fontWeight="500">Tableau de bord personnalisé premium</Text>
                        </Flex>
                    </Stack>
                </MotionBox>
            </Flex>

            {/* Right Side - Form */}
            <Flex flex={{ base: 1, lg: 1.2 }} align="center" justify="center" p={{ base: 6, md: 10 }}>
                <Box w="full" maxW="lg">
                    <MotionBox
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ duration: 0.6, delay: 0.2, ease: [0.16, 1, 0.3, 1] }}
                    >
                        <Stack spacing={8}>
                            <Box>
                                <Heading fontSize="3xl" mb={3} color="brand.900" letterSpacing="-0.5px">Créez votre compte</Heading>
                                <Text color="gray.500" fontSize="lg">
                                    Quelques informations suffisent pour commencer.
                                </Text>
                            </Box>

                            <Box as="form" onSubmit={handleSubmit}>
                                <VStack spacing={6}>
                                    <HStack spacing={4} w="full">
                                        <FormControl id="prenom" isRequired>
                                            <FormLabel fontWeight="600" color="brand.900">Prénom</FormLabel>
                                            <Input
                                                name="prenom"
                                                value={formData.prenom}
                                                onChange={handleChange}
                                                placeholder="Jean"
                                                size="lg"
                                                h="56px"
                                                bg="gray.50"
                                                border="1px solid"
                                                borderColor="gray.200"
                                                _hover={{ borderColor: 'gray.300' }}
                                            />
                                        </FormControl>
                                        <FormControl id="nom" isRequired>
                                            <FormLabel fontWeight="600" color="brand.900">Nom</FormLabel>
                                            <Input
                                                name="nom"
                                                value={formData.nom}
                                                onChange={handleChange}
                                                placeholder="Dupont"
                                                size="lg"
                                                h="56px"
                                                bg="gray.50"
                                                border="1px solid"
                                                borderColor="gray.200"
                                                _hover={{ borderColor: 'gray.300' }}
                                            />
                                        </FormControl>
                                    </HStack>

                                    <FormControl id="email" isRequired>
                                        <FormLabel fontWeight="600" color="brand.900">Adresse Email</FormLabel>
                                        <Input
                                            name="email"
                                            type="email"
                                            value={formData.email}
                                            onChange={handleChange}
                                            placeholder="nom@exemple.com"
                                            size="lg"
                                            h="56px"
                                            bg="gray.50"
                                            border="1px solid"
                                            borderColor="gray.200"
                                            _hover={{ borderColor: 'gray.300' }}
                                        />
                                    </FormControl>

                                    <FormControl id="telephone" isRequired>
                                        <FormLabel fontWeight="600" color="brand.900">Téléphone</FormLabel>
                                        <Input
                                            name="telephone"
                                            type="tel"
                                            value={formData.telephone}
                                            onChange={handleChange}
                                            placeholder="0555000000"
                                            size="lg"
                                            h="56px"
                                            bg="gray.50"
                                            border="1px solid"
                                            borderColor="gray.200"
                                            _hover={{ borderColor: 'gray.300' }}
                                        />
                                    </FormControl>

                                    <FormControl id="password" isRequired>
                                        <FormLabel fontWeight="600" color="brand.900">Mot de passe</FormLabel>
                                        <Input
                                            name="password"
                                            type="password"
                                            value={formData.password}
                                            onChange={handleChange}
                                            placeholder="••••••••"
                                            size="lg"
                                            h="56px"
                                            bg="gray.50"
                                            border="1px solid"
                                            borderColor="gray.200"
                                            _hover={{ borderColor: 'gray.300' }}
                                        />
                                    </FormControl>

                                    <FormControl id="role" isRequired>
                                        <FormLabel fontWeight="600" color="brand.900">Je suis un...</FormLabel>
                                        <Select 
                                            name="role" 
                                            value={formData.role} 
                                            onChange={handleChange}
                                            size="lg"
                                            h="56px"
                                            bg="gray.50"
                                            fontWeight="500"
                                            borderColor="gray.200"
                                            _hover={{ borderColor: 'gray.300' }}
                                        >
                                            <option value="customer">Client (Recherche de services)</option>
                                            <option value="contractor">Professionnel (Propose des services)</option>
                                        </Select>
                                        <Text fontSize="sm" color="gray.500" mt={2}>
                                            Les professionnels pourront compléter leur profil métier plus tard.
                                        </Text>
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
                                        Créer mon compte
                                    </Button>
                                </VStack>
                            </Box>

                            <Text align="center" color="gray.500" fontSize="md">
                                Vous avez déjà un compte ?{' '}
                                <Link as={RouterLink} to="/login" color="brand.900" fontWeight="700" textDecoration="underline" textUnderlineOffset="4px">
                                    Se connecter
                                </Link>
                            </Text>
                        </Stack>
                    </MotionBox>
                </Box>
            </Flex>
        </Flex>
    );
}
