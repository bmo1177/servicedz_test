import { Heading, Text, Box } from '@chakra-ui/react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../layouts/DashboardLayout';
import Sidebar from '../components/Sidebar';

import { Routes, Route } from 'react-router-dom';
import CreateCommande from './CreateCommande';
import MyCommandes from './MyCommandes';
import CommandeDetails from './CommandeDetails';
import PrestataireProfile from './PrestataireProfile';
import ServicesManage from './ServicesManage';
import PrestataireJobs from './PrestataireJobs';
import AdminUsers from './AdminUsers';
import AdminVerifications from './AdminVerifications';
import AdminReports from './AdminReports';
import AIStats from './AIStats';

const Favorites = () => <Box p={4}>Favorites Placeholder</Box>;

function DashboardHome() {
    const { user } = useAuth();
    return (
        <Box>
            <Box bg="brand.900" borderRadius="2xl" p={10} color="white" mb={8} boxShadow="xl" position="relative" overflow="hidden">
                <Box position="absolute" top="-20%" right="-5%" w="200px" h="200px" bg="whiteAlpha.100" rounded="full" filter="blur(40px)" />
                <Box position="absolute" bottom="-20%" right="15%" w="300px" h="300px" bg="accent.500" opacity="0.15" rounded="full" filter="blur(60px)" />
                <Heading size="2xl" mb={4} fontWeight="800" letterSpacing="-0.5px">
                    Bonjour, {user?.username || 'Utilisateur'} 👋
                </Heading>
                <Text fontSize="lg" opacity={0.9} lineHeight="1.6" maxW="2xl">
                    Bienvenue sur votre espace personnel <strong>{user?.role}</strong>. Voici ce qui se passe aujourd'hui.
                </Text>
            </Box>

            <Box p={8} border="1px solid" borderColor="gray.100" borderRadius="2xl" bg="white" className="glass-card">
                <Heading size="md" mb={4} color="brand.900" fontWeight="700">Accès Rapide</Heading>
                <Text color="gray.600" fontSize="lg" lineHeight="1.6">
                    {user?.role === 'Admin' && "Consultez les statistiques globales, vérifiez les nouveaux profils professionnels et traitez les réclamations."}
                    {user?.role === 'Prestataire' && "Ajoutez de nouveaux services, mettez à jour votre calendrier et répondez aux messages de vos clients."}
                    {user?.role === 'Demandeur' && "Explorez les meilleurs profils, publiez de nouvelles demandes de services et gérez vos devis."}
                </Text>
            </Box>
        </Box>
    );
}

export default function Dashboard() {
    return (
        <DashboardLayout sidebar={Sidebar}>
            <Routes>
                <Route path="/" element={<DashboardHome />} />

                {/* Demandeur Routes */}
                <Route path="commandes" element={<MyCommandes />} />
                <Route path="commandes/new" element={<CreateCommande />} />
                <Route path="commandes/:id" element={<CommandeDetails />} />
                <Route path="favorites" element={<Favorites />} />

                {/* Prestataire Routes */}
                <Route path="profile" element={<PrestataireProfile />} />
                <Route path="services" element={<ServicesManage />} />
                <Route path="jobs" element={<PrestataireJobs />} />

                {/* Admin Routes */}
                <Route path="users" element={<AdminUsers />} />
                <Route path="verifications" element={<AdminVerifications />} />
                <Route path="reports" element={<AdminReports />} />
                <Route path="stats" element={<AIStats />} />
            </Routes>
        </DashboardLayout>
    );
}
