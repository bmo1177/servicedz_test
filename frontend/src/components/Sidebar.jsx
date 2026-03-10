import { Box, VStack, Button, Icon, Text, Flex } from '@chakra-ui/react';
import { NavLink, useLocation } from 'react-router-dom';
import {
    FiHome,
    FiBriefcase,
    FiUser,
    FiSettings,
    FiFolder,
    FiStar,
    FiUsers,
    FiShield,
    FiBarChart2,
} from 'react-icons/fi';
import { useAuth } from '../context/AuthContext';

const roleLinks = {
    Admin: [
        { name: 'Vue d\'ensemble', icon: FiHome, path: '/dashboard' },
        { name: 'Utilisateurs', icon: FiUsers, path: '/dashboard/users' },
        { name: 'Vérifications', icon: FiShield, path: '/dashboard/verifications' },
        { name: 'Signalements', icon: FiStar, path: '/dashboard/reports' },
        { name: 'Statistiques', icon: FiBarChart2, path: '/dashboard/stats' },
    ],
    Prestataire: [
        { name: 'Mon Tableau de bord', icon: FiHome, path: '/dashboard' },
        { name: 'Mes Services', icon: FiBriefcase, path: '/dashboard/services' },
        { name: 'Offres (Jobs)', icon: FiFolder, path: '/dashboard/jobs' },
        { name: 'Mon Profil', icon: FiUser, path: '/dashboard/profile' },
    ],
    Demandeur: [
        { name: 'Mon Tableau de bord', icon: FiHome, path: '/dashboard' },
        { name: 'Mes Commandes', icon: FiFolder, path: '/dashboard/commandes' },
        { name: 'Créer Commande', icon: FiBriefcase, path: '/dashboard/commandes/new' },
        { name: 'Favoris', icon: FiStar, path: '/dashboard/favorites' },
        { name: 'Mon Profil', icon: FiUser, path: '/dashboard/profile' },
    ]
};

export default function Sidebar() {
    const { user } = useAuth();
    const links = roleLinks[user?.role] || [];
    const location = useLocation();

    return (
        <Box 
            bg="white" 
            p="6" 
            borderRadius="2xl" 
            boxShadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)" 
            border="1px solid"
            borderColor="gray.100"
            position="sticky"
            top="100px" // Account for navbar
            className="glass-card"
        >
            <Text fontSize="xs" fontWeight="700" color="gray.400" textTransform="uppercase" letterSpacing="0.1em" mb={4} px={3}>
                Menu
            </Text>
            <VStack align="stretch" spacing="2">
                {links.map((link) => {
                    const isActive = link.path === '/dashboard' 
                        ? location.pathname === '/dashboard' 
                        : location.pathname.startsWith(link.path);

                    return (
                        <Button
                            key={link.name}
                            as={NavLink}
                            to={link.path}
                            end={link.path === '/dashboard'}
                            variant="ghost"
                            justifyContent="flex-start"
                            size="md"
                            h="48px"
                            fontWeight={isActive ? "600" : "500"}
                            color={isActive ? "brand.900" : "brand.500"}
                            bg={isActive ? "brand.50" : "transparent"}
                            _hover={{
                                bg: isActive ? "brand.100" : "gray.50",
                                color: "brand.900",
                                transform: "translateX(4px)"
                            }}
                            transition="all 0.2s cubic-bezier(0.4, 0, 0.2, 1)"
                            sx={{
                                '&.active': {
                                    bg: 'brand.50',
                                    color: 'brand.900',
                                    fontWeight: '600',
                                    borderRight: '3px solid',
                                    borderColor: 'accent.500',
                                    borderRadius: '10px 0 0 10px'
                                }
                            }}
                        >
                            <Flex align="center" gap={3}>
                                <Icon as={link.icon} boxSize={5} color={isActive ? "accent.500" : "gray.400"} />
                                <Text>{link.name}</Text>
                            </Flex>
                        </Button>
                    );
                })}
            </VStack>
            
            <Box mt={10} p={5} bg="brand.50" rounded="xl" border="1px solid" borderColor="brand.100">
                <Text fontSize="sm" fontWeight="600" color="brand.900">Besoin d'aide ?</Text>
                <Text fontSize="xs" color="brand.600" mt={2} mb={4} lineHeight="1.5">Consultez notre FAQ ou contactez l'assistance platforme.</Text>
                <Button size="sm" w="full" variant="outline" borderColor="brand.300" color="brand.900" bg="white" _hover={{ bg: "brand.100", transform: "translateY(-1px)" }}>
                    Centre d'aide
                </Button>
            </Box>
        </Box>
    );
}
