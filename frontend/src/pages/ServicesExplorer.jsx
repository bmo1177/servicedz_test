import { useState, useEffect } from 'react';
import {
    Box,
    Container,
    Heading,
    Text,
    SimpleGrid,
    Card,
    CardBody,
    Image,
    Badge,
    Spinner,
    Flex,
    Icon,
    Input,
    InputGroup,
    InputLeftElement,
    InputRightElement,
    IconButton,
    Button
} from '@chakra-ui/react';
import { SearchIcon, CloseIcon } from '@chakra-ui/icons';
import { FiStar } from 'react-icons/fi';
import api from '../services/api';
import Navbar from '../components/Navbar';
import { motion } from 'framer-motion';

const MotionBox = motion(Box);

export default function ServicesExplorer() {
    const [services, setServices] = useState([]);
    const [loading, setLoading] = useState(true);
    const [searchQuery, setSearchQuery] = useState('');

    const fetchServices = async (query = '') => {
        setLoading(true);
        try {
            const url = query ? `/search/services/?q=${encodeURIComponent(query)}` : '/search/services/';
            const response = await api.get(url);
            // Handling pagination if present (e.g. response.data.results)
            const results = response.data.results ? response.data.results : response.data;
            setServices(results || []);
        } catch (err) {
            console.error("Erreur de chargement des services:", err);
            setServices([]);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchServices();
    }, []);

    const handleSearch = (e) => {
        if (e.key === 'Enter') {
            fetchServices(searchQuery);
        }
    };

    const clearSearch = () => {
        setSearchQuery('');
        fetchServices('');
    };

    return (
        <Box minH="100vh" bg="gray.50" overflowX="hidden">
            <Navbar />
            
            <Box bg="brand.900" py={20} position="relative" overflow="hidden">
                <Box position="absolute" top="-20%" left="-5%" w="300px" h="300px" bg="whiteAlpha.100" rounded="full" filter="blur(50px)" />
                <Box position="absolute" bottom="-20%" right="10%" w="400px" h="400px" bg="accent.500" opacity="0.15" rounded="full" filter="blur(80px)" />
                
                <Container maxW="7xl" position="relative" zIndex={1}>
                    <Heading size="2xl" color="white" mb={4} fontWeight="800" letterSpacing="-0.5px">
                        Explorer les <Text as="span" color="accent.500">Services</Text>
                    </Heading>
                    <Text fontSize="xl" color="whiteAlpha.800" maxW="2xl" mb={10} lineHeight="1.6">
                        Recherchez parmi des milliers de professionnels qualifiés et trouvez celui qui correspond parfaitement à vos besoins.
                    </Text>

                    <InputGroup size="lg" maxW="xl" bg="white" rounded="xl" shadow="xl">
                        <InputLeftElement pointerEvents="none" h="full" pl={4}>
                            <SearchIcon color="gray.400" />
                        </InputLeftElement>
                        <Input 
                            placeholder="De quel type de service avez-vous besoin ?"
                            value={searchQuery}
                            onChange={(e) => setSearchQuery(e.target.value)}
                            onKeyDown={handleSearch}
                            border="none"
                            h="60px"
                            pl={14}
                            fontSize="lg"
                            _focus={{ boxShadow: "none" }}
                            rounded="xl"
                        />
                        {searchQuery && (
                            <InputRightElement h="full" pr={2}>
                                <IconButton 
                                    icon={<CloseIcon />} 
                                    size="sm" 
                                    variant="ghost" 
                                    onClick={clearSearch} 
                                    aria-label="Effacer la recherche"
                                />
                            </InputRightElement>
                        )}
                    </InputGroup>
                </Container>
            </Box>

            <Container maxW="7xl" py={12}>
                {loading ? (
                    <Flex justify="center" py={20}>
                        <Spinner size="xl" color="brand.500" thickness="4px" />
                    </Flex>
                ) : services.length === 0 ? (
                    <Flex justify="center" py={20} direction="column" align="center">
                        <Heading size="md" color="gray.500">Aucun service trouvé pour "{searchQuery}"</Heading>
                        <Button mt={4} variant="outline" colorScheme="brand" onClick={clearSearch}>Afficher tous les services</Button>
                    </Flex>
                ) : (
                    <SimpleGrid columns={{ base: 1, md: 2, lg: 3 }} spacing={8}>
                        {services.map((item, index) => (
                            <MotionBox
                                key={item.id_offre || index}
                                initial={{ opacity: 0, y: 20 }}
                                animate={{ opacity: 1, y: 0 }}
                                transition={{ duration: 0.4, delay: index * 0.05 }}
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
                                        transform: 'translateY(-6px)',
                                        boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)',
                                        borderColor: 'brand.200'
                                    }}
                                    h="full"
                                >
                                    <Box position="relative">
                                        <Box bgGradient="linear(to-br, gray.50, gray.100)" height="180px" display="flex" alignItems="center" justifyContent="center">
                                            {/* Si vous avez une image dans la base, utilisez Image. Sinon, placeholder */}
                                            <Icon as={FiStar} boxSize={8} color="gray.300" />
                                        </Box>
                                        <Badge 
                                            position="absolute" 
                                            top={4} 
                                            left={4} 
                                            bg="brand.900"
                                            color="white" 
                                            rounded="full" 
                                            px={3} 
                                            py={1}
                                        >
                                            {item.categorie_nom || "Service"}
                                        </Badge>
                                        {item.prestataire_verifie && (
                                            <Badge position="absolute" top={4} right={4} colorScheme="green" rounded="full" px={3} py={1}>
                                                Vérifié
                                            </Badge>
                                        )}
                                    </Box>
                                    <CardBody p={6} display="flex" flexDirection="column">
                                        <Heading size="md" mb={2} color="brand.900" fontWeight="700" noOfLines={2}>
                                            {item.titre}
                                        </Heading>
                                        <Text fontSize="sm" color="gray.500" mb={4} noOfLines={2} flex="1">
                                            {item.description}
                                        </Text>

                                        <Flex align="center" justify="space-between" mt="auto">
                                            <Box>
                                                <Text fontSize="xs" color="gray.500" textTransform="uppercase" letterSpacing="wide" fontWeight="600">
                                                    Prestataire
                                                </Text>
                                                <Text fontSize="sm" fontWeight="600" color="gray.800">
                                                    {item.nom_entreprise || "Indépendant"}
                                                </Text>
                                            </Box>
                                            {item.note_moyenne ? (
                                                <Flex align="center" bg="orange.50" px={2} py={1} rounded="md">
                                                    <FiStar color="#ed8936" fill="#ed8936" />
                                                    <Text fontSize="sm" fontWeight="bold" ml={1} color="orange.600">
                                                        {item.note_moyenne}
                                                    </Text>
                                                </Flex>
                                            ) : (
                                                <Text fontSize="xs" color="gray.400">Nouveau</Text>
                                            )}
                                        </Flex>
                                        
                                        <Box borderTop="1px solid" borderColor="gray.100" mt={5} pt={4}>
                                            <Flex justify="space-between" align="center">
                                                <Text fontSize="lg" fontWeight="800" color="brand.900">
                                                    {item.prix_dzd} DZD
                                                </Text>
                                                <Button size="sm" colorScheme="brand" variant="outline" rounded="full">
                                                    Détails
                                                </Button>
                                            </Flex>
                                        </Box>
                                    </CardBody>
                                </Card>
                            </MotionBox>
                        ))}
                    </SimpleGrid>
                )}
            </Container>
        </Box>
    );
}
