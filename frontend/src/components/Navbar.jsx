import {
    Box,
    Flex,
    Text,
    IconButton,
    Button,
    Stack,
    Collapse,
    Icon,
    useColorModeValue,
    useBreakpointValue,
    useDisclosure,
} from '@chakra-ui/react';
import {
    HamburgerIcon,
    CloseIcon,
} from '@chakra-ui/icons';
import { useAuth } from '../context/AuthContext';
import { Link as RouterLink, useNavigate } from 'react-router-dom';

export default function Navbar() {
    const { isOpen, onToggle } = useDisclosure();
    const { user, logout } = useAuth();
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <Box 
            position="sticky" 
            top="0" 
            zIndex="banner" 
            className="glass"
            borderBottom="1px solid"
            borderColor="blackAlpha.100"
        >
            <Flex
                minH={'80px'}
                py={{ base: 2 }}
                px={{ base: 6, md: 10 }}
                align={'center'}
                maxW="8xl"
                mx="auto"
            >
                <Flex
                    flex={{ base: 1, md: 'auto' }}
                    ml={{ base: -2 }}
                    display={{ base: 'flex', md: 'none' }}>
                    <IconButton
                        onClick={onToggle}
                        icon={isOpen ? <CloseIcon w={4} h={4} /> : <HamburgerIcon w={6} h={6} />}
                        variant={'ghost'}
                        aria-label={'Toggle Navigation'}
                    />
                </Flex>
                <Flex flex={{ base: 1 }} justify={{ base: 'center', md: 'start' }} align="center">
                    <Text
                        as={RouterLink}
                        to="/"
                        textAlign={useBreakpointValue({ base: 'center', md: 'left' })}
                        fontFamily={'heading'}
                        fontSize="2xl"
                        fontWeight="700"
                        color="brand.900"
                        letterSpacing="-0.5px"
                        _hover={{ opacity: 0.8 }}
                        transition="opacity 0.2s"
                    >
                        Service<Text as="span" color="accent.500">Platform</Text>
                    </Text>

                    <Flex display={{ base: 'none', md: 'flex' }} ml={12}>
                        <DesktopNav user={user} />
                    </Flex>
                </Flex>

                <Stack
                    flex={{ base: 1, md: 0 }}
                    justify={'flex-end'}
                    direction={'row'}
                    spacing={4}>
                    {!user ? (
                        <>
                            <Button 
                                as={RouterLink} 
                                to="/login" 
                                fontSize={'sm'} 
                                fontWeight={600} 
                                variant={'ghost'} 
                                color="brand.800"
                                _hover={{ bg: 'brand.50', color: 'brand.900' }}
                            >
                                Se connecter
                            </Button>
                            <Button
                                as={RouterLink}
                                to="/register"
                                display={{ base: 'none', md: 'inline-flex' }}
                                fontSize={'sm'}
                                fontWeight={600}
                                colorScheme="brand"
                                px={6}
                                size="md"
                            >
                                S'inscrire
                            </Button>
                        </>
                    ) : (
                        <>
                            <Button 
                                as={RouterLink} 
                                to="/dashboard" 
                                fontSize={'sm'} 
                                fontWeight={600} 
                                variant={'outline'} 
                                colorScheme="brand"
                                borderRadius="full"
                            >
                                Tableau de bord
                            </Button>
                            <Button
                                onClick={handleLogout}
                                display={{ base: 'none', md: 'inline-flex' }}
                                fontSize={'sm'}
                                fontWeight={600}
                                variant="ghost"
                                color="red.500"
                                _hover={{
                                    bg: 'red.50',
                                }}>
                                Déconnexion
                            </Button>
                        </>
                    )}
                </Stack>
            </Flex>

            <Collapse in={isOpen} animateOpacity>
                <MobileNav user={user} handleLogout={handleLogout} />
            </Collapse>
        </Box>
    );
}

const DesktopNav = ({ user }) => {
    return (
        <Stack direction={'row'} spacing={6} align="center">
            <LinkItem to="/" label="Accueil" />
            <LinkItem to="/services" label="Explorer" />
            {user && <LinkItem to="/dashboard" label="Mon Espace" />}
        </Stack>
    );
};

const LinkItem = ({ to, label }) => (
    <Box
        as={RouterLink}
        to={to}
        p={2}
        fontSize={'sm'}
        fontWeight={500}
        color="brand.600"
        transition="all 0.2s"
        _hover={{
            textDecoration: 'none',
            color: 'brand.900',
            transform: 'translateY(-1px)'
        }}>
        {label}
    </Box>
);

const MobileNav = ({ user, handleLogout }) => {
    return (
        <Stack bg="white" p={6} display={{ md: 'none' }} shadow="xl" borderTop="1px solid" borderColor="gray.100">
            <MobileNavItem label="Accueil" to="/" />
            <MobileNavItem label="Explorer" to="/services" />
            {user ? (
                <>
                    <MobileNavItem label="Tableau de bord" to="/dashboard" />
                    <Stack spacing={4} onClick={handleLogout} mt={2}>
                        <Flex
                            py={2}
                            as="button"
                            justify={'space-between'}
                            align={'center'}
                            _hover={{ textDecoration: 'none' }}>
                            <Text fontWeight={600} color="red.500">
                                Déconnexion
                            </Text>
                        </Flex>
                    </Stack>
                </>
            ) : (
                <>
                    <MobileNavItem label="Se connecter" to="/login" />
                    <MobileNavItem label="S'inscrire" to="/register" />
                </>
            )}
        </Stack>
    );
};

const MobileNavItem = ({ label, to }) => {
    return (
        <Stack spacing={4}>
            <Flex
                py={2}
                as={RouterLink}
                to={to}
                justify={'space-between'}
                align={'center'}
                _hover={{ textDecoration: 'none' }}>
                <Text fontWeight={600} color="brand.800">
                    {label}
                </Text>
            </Flex>
        </Stack>
    );
};
