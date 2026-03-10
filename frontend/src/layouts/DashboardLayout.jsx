import { Box, Flex, Container } from '@chakra-ui/react';
import Navbar from '../components/Navbar';

export default function DashboardLayout({ children, sidebar: Sidebar }) {
    return (
        <Box minH="100vh" bg="gray.50" display="flex" flexDirection="column">
            <Navbar />
            <Box flex="1" py={8}>
                <Container maxW="7xl" h="full">
                    <Flex direction={{ base: 'column', md: 'row' }} h="full" gap={8}>
                        {Sidebar && (
                            <Box w={{ base: 'full', md: '280px' }} flexShrink={0}>
                                <Sidebar />
                            </Box>
                        )}
                        <Box 
                            flex="1" 
                            bg="white" 
                            p={{ base: 6, md: 8 }} 
                            borderRadius="2xl" 
                            boxShadow="sm" 
                            border="1px solid"
                            borderColor="gray.100"
                            minH="80vh"
                        >
                            {children}
                        </Box>
                    </Flex>
                </Container>
            </Box>
        </Box>
    );
}
