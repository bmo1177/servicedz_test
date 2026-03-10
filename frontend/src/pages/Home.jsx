import { useState, useEffect } from 'react';
import { Box, Heading, Text, Button, Container, Stack, SimpleGrid, Card, CardBody, Image, Badge, Spinner, Flex, Icon } from '@chakra-ui/react';
import { Link as RouterLink } from 'react-router-dom';
import { FiStar, FiArrowRight, FiCheckCircle } from 'react-icons/fi';
import api from '../services/api';
import Navbar from '../components/Navbar';
import { motion } from 'framer-motion';

const MotionBox = motion(Box);
const MotionStack = motion(Stack);

function TrendingSection() {
    const [trending, setTrending] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchTrending = async () => {
            try {
                const response = await api.get('/ai/trending/');
                setTrending(response.data);
            } catch (err) {
                console.error("Erreur chargement tendances:", err);
            } finally {
                setLoading(false);
            }
        };
        fetchTrending();
    }, []);

    if (loading) {
        return <Box textAlign="center" py={20}><Spinner size="xl" color="brand.500" thickness="4px" /></Box>;
    }

    if (trending.length === 0) return null;

    return (
        <Box py={20} bg="gray.50" position="relative">
            <Container maxW="7xl">
                <MotionBox
                    initial={{ opacity: 0, y: 20 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    viewport={{ once: true }}
                    transition={{ duration: 0.6 }}
                >
                    <Flex justify="space-between" align="end" mb={10}>
                        <Box>
                            <Badge bg="accent.500" color="white" rounded="full" px={3} py={1} mb={3} fontSize="sm">
                                POPULAIRE
                            </Badge>
                            <Heading size="xl" fontWeight="800" color="brand.900" letterSpacing="-0.5px">
                                Prestataires Tendances
                            </Heading>
                            <Text color="gray.500" mt={2} fontSize="lg">
                                Découvrez les professionnels les plus sollicités de la semaine.
                            </Text>
                        </Box>
                        <Button variant="ghost" colorScheme="brand" rightIcon={<FiArrowRight />} display={{ base: 'none', md: 'flex' }}>
                            Tout voir
                        </Button>
                    </Flex>
                </MotionBox>

                <SimpleGrid columns={{ base: 1, md: 2, lg: 4 }} spacing={8}>
                    {trending.map((item, index) => (
                        <MotionBox
                            key={item.id}
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ duration: 0.5, delay: index * 0.1 }}
                        >
                            <Card 
                                variant="elevated" 
                                overflow="hidden" 
                                rounded="2xl"
                                border="1px solid"
                                borderColor="gray.100"
                                bg="white"
                                transition="all 0.3s cubic-bezier(.08,.52,.52,1)"
                                _hover={{ 
                                    transform: 'translateY(-8px)',
                                    boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)',
                                    borderColor: 'brand.200'
                                }}
                                h="full"
                            >
                                <Box position="relative">
                                    {item.image_url ? (
                                        <Image src={item.image_url} height="200px" width="100%" objectFit="cover" alt={item.titre} />
                                    ) : (
                                        <Box bgGradient="linear(to-br, gray.100, gray.200)" height="200px" display="flex" alignItems="center" justifyContent="center">
                                            <Icon as={FiStar} boxSize={10} color="gray.400" />
                                        </Box>
                                    )}
                                    <Badge 
                                        position="absolute" 
                                        top={4} 
                                        right={4} 
                                        colorScheme="green" 
                                        variant="solid" 
                                        rounded="full" 
                                        px={3} 
                                        py={1}
                                        boxShadow="md"
                                    >
                                        Score: {(item.score_confiance * 100).toFixed(0)}
                                    </Badge>
                                </Box>
                                <CardBody p={6}>
                                    <Heading size="md" mb={2} noOfLines={1} color="gray.800" fontWeight="700">
                                        {item.titre}
                                    </Heading>
                                    <Text fontSize="md" color="gray.600" noOfLines={2} mb={4} minH="48px">
                                        {item.description}
                                    </Text>
                                    <Flex align="center" justify="space-between" borderTop="1px solid" borderColor="gray.100" pt={4}>
                                        <Text fontSize="sm" color="brand.600" fontWeight="600">
                                            Voir le profil
                                        </Text>
                                        {item.note_moyenne && (
                                            <Flex align="center" bg="orange.50" px={2} py={1} rounded="md">
                                                <FiStar color="#ed8936" fill="#ed8936" />
                                                <Text fontSize="sm" fontWeight="bold" ml={1} color="orange.600">
                                                    {item.note_moyenne}
                                                </Text>
                                            </Flex>
                                        )}
                                    </Flex>
                                </CardBody>
                            </Card>
                        </MotionBox>
                    ))}
                </SimpleGrid>
            </Container>
        </Box>
    );
}

export default function Home() {
    return (
        <Box minH="100vh" bg="gray.50" overflowX="hidden">
            <Navbar />
            
            {/* Hero Section */}
            <Box position="relative" overflow="hidden">
                {/* Background Blobs */}
                <Box position="absolute" top="-10%" left="-10%" w="50vw" h="50vw" bg="brand.50" rounded="full" filter="blur(100px)" opacity={0.8} zIndex={0} />
                <Box position="absolute" bottom="-20%" right="-10%" w="40vw" h="40vw" bg="brand.100" rounded="full" filter="blur(120px)" opacity={0.6} zIndex={0} />
                
                <Container maxW={'7xl'} position="relative" zIndex={1}>
                    <Stack
                        align={'center'}
                        spacing={{ base: 8, md: 10 }}
                        py={{ base: 20, md: 32 }}
                        direction={{ base: 'column', lg: 'row' }}>
                        <MotionStack 
                            flex={1} 
                            spacing={{ base: 5, md: 7 }}
                            initial={{ opacity: 0, x: -30 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ duration: 0.7 }}
                        >
                            <Badge alignSelf="flex-start" rounded="full" px={4} py={1.5} textTransform="none" fontSize="sm" fontWeight="600" bg="brand.900" color="white" border="1px solid" borderColor="brand.800">
                                ✨ La nouvelle façon de trouver des pros
                            </Badge>
                            <Heading
                                lineHeight={1.1}
                                fontWeight={800}
                                letterSpacing="-1px"
                                fontSize={{ base: '4xl', sm: '5xl', lg: '7xl' }}>
                                <Text color="brand.900" as={'span'}>
                                    Trouvez les meilleurs
                                </Text>
                                <br />
                                <Text as={'span'} color="accent.500">
                                    prestataires locaux
                                </Text>
                            </Heading>
                            <Text color={'gray.500'} fontSize={{ base: 'lg', lg: 'xl' }} maxW="2xl" lineHeight="1.7">
                                La plateforme intelligente pour connecter les demandeurs de services avec
                                les professionnels qualifiés de votre région. Publiez vos commandes, comparez les offres, et réservez en toute confiance.
                            </Text>
                            <Stack spacing={{ base: 4, sm: 6 }} direction={{ base: 'column', sm: 'row' }} pt={4}>
                                <Button
                                    as={RouterLink}
                                    to="/register"
                                    size="xl"
                                    h="56px"
                                    px={10}
                                    colorScheme="brand"
                                    rounded="xl"
                                    fontSize="lg"
                                >
                                    Commencer maintenant
                                </Button>
                                <Button
                                    as={RouterLink}
                                    to="/login"
                                    size="xl"
                                    h="56px"
                                    px={10}
                                    variant="outline"
                                    rounded="xl"
                                    fontSize="lg"
                                >
                                    Je suis déjà inscrit
                                </Button>
                            </Stack>
                            <Flex align="center" gap={4} pt={4} color="gray.500" fontSize="sm">
                                <Flex align="center" gap={1}><Icon as={FiCheckCircle} color="green.500" /> Inscription gratuite</Flex>
                                <Flex align="center" gap={1}><Icon as={FiCheckCircle} color="green.500" /> Profils vérifiés</Flex>
                            </Flex>
                        </MotionStack>
                        
                        <Flex
                            flex={1}
                            justify={'center'}
                            align={'center'}
                            position={'relative'}
                            w={'full'}>
                            <MotionBox
                                initial={{ opacity: 0, scale: 0.8 }}
                                animate={{ opacity: 1, scale: 1 }}
                                transition={{ duration: 0.8, delay: 0.2 }}
                                position="relative"
                                height="400px"
                                rounded="2xl"
                                boxShadow="2xl"
                                width="full"
                                overflow="hidden"
                                border="1px solid"
                                borderColor="gray.100"
                            >
                                <Image
                                    alt={'Hero Image'}
                                    fit={'cover'}
                                    align={'center'}
                                    w={'100%'}
                                    h={'100%'}
                                    src={'https://images.unsplash.com/photo-1581578731548-c64695cc6952?ixlib=rb-1.2.1&ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&auto=format&fit=crop&w=2070&q=80'}
                                />
                                <Box position="absolute" inset="0" bgGradient="linear(to-t, blackAlpha.600, transparent)" />
                                <Box position="absolute" bottom={6} left={6} color="white">
                                    <Badge colorScheme="green" mb={2}>Professionnel Vérifié</Badge>
                                    <Heading size="md">Services de Nettoyage Pro</Heading>
                                    <Flex align="center" mt={1}>
                                        <FiStar fill="white" />
                                        <Text ml={1} fontWeight="bold">4.9/5</Text>
                                        <Text ml={2} fontSize="sm" opacity={0.8}>(128 avis)</Text>
                                    </Flex>
                                </Box>
                            </MotionBox>
                        </Flex>
                    </Stack>
                </Container>
            </Box>
            
            <TrendingSection />
        </Box>
    );
}
