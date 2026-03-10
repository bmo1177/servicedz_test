import { useState, useEffect } from 'react';
import {
    Box,
    Heading,
    Text,
    VStack,
    HStack,
    Button,
    useToast,
    Flex,
    Spinner,
    IconButton,
    useDisclosure,
    Modal,
    ModalOverlay,
    ModalContent,
    ModalHeader,
    ModalFooter,
    ModalBody,
    ModalCloseButton,
    FormControl,
    FormLabel,
    Input,
    Textarea
} from '@chakra-ui/react';
import { FiEdit, FiTrash2, FiPlus } from 'react-icons/fi';
import api from '../services/api';

export default function ServicesManage() {
    const [services, setServices] = useState([]);
    const [loading, setLoading] = useState(true);
    const { isOpen, onOpen, onClose } = useDisclosure();
    const [currentService, setCurrentService] = useState({ nom: '', description: '', tarif_base: '' });
    const [isEditing, setIsEditing] = useState(false);
    const toast = useToast();

    const fetchServices = async () => {
        try {
            const response = await api.get('/prestataires/services/');
            setServices(response.data);
        } catch (error) {
            toast({ title: 'Erreur de chargement', status: 'error' });
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchServices();
    }, []);

    const handleOpenModal = (service = null) => {
        if (service) {
            setCurrentService(service);
            setIsEditing(true);
        } else {
            setCurrentService({ nom: '', description: '', tarif_base: '' });
            setIsEditing(false);
        }
        onOpen();
    };

    const handleSave = async () => {
        try {
            if (isEditing) {
                await api.put(`/prestataires/services/${currentService.id}/`, currentService);
                toast({ title: 'Service mis à jour', status: 'success' });
            } else {
                await api.post('/prestataires/services/', currentService);
                toast({ title: 'Service ajouté', status: 'success' });
            }
            fetchServices();
            onClose();
        } catch (error) {
            toast({ title: 'Erreur', status: 'error' });
        }
    };

    const handleDelete = async (id) => {
        if (window.confirm("Êtes-vous sûr de vouloir supprimer ce service ?")) {
            try {
                await api.delete(`/prestataires/services/${id}/`);
                toast({ title: 'Service supprimé', status: 'info' });
                fetchServices();
            } catch (error) {
                toast({ title: 'Erreur', status: 'error' });
            }
        }
    };

    if (loading) return <Flex justify="center"><Spinner size="xl" /></Flex>;

    return (
        <Box>
            <Flex justify="space-between" align="center" mb={6}>
                <Heading size="lg">Mes Services</Heading>
                <Button leftIcon={<FiPlus />} colorScheme="blue" onClick={() => handleOpenModal()}>
                    Ajouter
                </Button>
            </Flex>

            {services.length === 0 ? (
                <Text color="gray.500">Vous n'avez ajouté aucun service.</Text>
            ) : (
                <VStack spacing={4} align="stretch">
                    {services.map(service => (
                        <Box key={service.id} p={5} shadow="md" borderWidth="1px" borderRadius="md" bg="white">
                            <Flex justify="space-between" align="center">
                                <Box>
                                    <Heading size="md">{service.nom}</Heading>
                                    <Text mt={2} color="gray.600">{service.description}</Text>
                                    <Text mt={2} fontWeight="bold" color="blue.600">{service.tarif_base} DZD</Text>
                                </Box>
                                <HStack>
                                    <IconButton icon={<FiEdit />} aria-label="Editer" onClick={() => handleOpenModal(service)} />
                                    <IconButton icon={<FiTrash2 />} aria-label="Supprimer" colorScheme="red" onClick={() => handleDelete(service.id)} />
                                </HStack>
                            </Flex>
                        </Box>
                    ))}
                </VStack>
            )}

            {/* Modal Add/Edit */}
            <Modal isOpen={isOpen} onClose={onClose}>
                <ModalOverlay />
                <ModalContent>
                    <ModalHeader>{isEditing ? 'Modifier le service' : 'Nouveau service'}</ModalHeader>
                    <ModalCloseButton />
                    <ModalBody>
                        <VStack spacing={4}>
                            <FormControl isRequired>
                                <FormLabel>Nom du service</FormLabel>
                                <Input value={currentService.nom} onChange={(e) => setCurrentService({ ...currentService, nom: e.target.value })} />
                            </FormControl>
                            <FormControl isRequired>
                                <FormLabel>Description</FormLabel>
                                <Textarea value={currentService.description} onChange={(e) => setCurrentService({ ...currentService, description: e.target.value })} />
                            </FormControl>
                            <FormControl isRequired>
                                <FormLabel>Tarif de base (DZD)</FormLabel>
                                <Input type="number" value={currentService.tarif_base} onChange={(e) => setCurrentService({ ...currentService, tarif_base: e.target.value })} />
                            </FormControl>
                        </VStack>
                    </ModalBody>
                    <ModalFooter>
                        <Button variant="ghost" mr={3} onClick={onClose}>Annuler</Button>
                        <Button colorScheme="blue" onClick={handleSave}>Enregistrer</Button>
                    </ModalFooter>
                </ModalContent>
            </Modal>
        </Box>
    );
}
