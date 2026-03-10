import React, { useState } from 'react';
import { View, StyleSheet, ScrollView, Image, TouchableOpacity } from 'react-native';
import { TextInput, Button, Title, Text, Surface, IconButton, HelperText } from 'react-native-paper';
import * as ImagePicker from 'expo-image-picker';
import api from '../../services/api';

const CreateCommandeScreen = ({ route, navigation }) => {
    const service = route.params?.service;
    const [description, setDescription] = useState('');
    const [image, setImage] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const pickImage = async () => {
        const result = await ImagePicker.launchImageLibraryAsync({
            mediaTypes: ImagePicker.MediaTypeOptions.Images,
            allowsEditing: true,
            aspect: [4, 3],
            quality: 0.7,
        });

        if (!result.canceled) {
            setImage(result.assets[0].uri);
        }
    };

    const takePhoto = async () => {
        const { status } = await ImagePicker.requestCameraPermissionsAsync();
        if (status !== 'granted') {
            setError('Permission de caméra refusée');
            return;
        }

        const result = await ImagePicker.launchCameraAsync({
            allowsEditing: true,
            aspect: [4, 3],
            quality: 0.7,
        });

        if (!result.canceled) {
            setImage(result.assets[0].uri);
        }
    };

    const handleSubmit = async () => {
        if (!description) {
            setError('Veuillez décrire votre besoin');
            return;
        }
        setLoading(true);
        setError('');

        try {
            const formData = new FormData();
            formData.append('description', description);
            if (service) formData.append('service_id', service.id);

            if (image) {
                const filename = image.split('/').pop();
                const match = /\.(\w+)$/.exec(filename);
                const type = match ? `image/${match[1]}` : `image`;
                formData.append('photo', { uri: image, name: filename, type });
            }

            await api.post('/commandes/', formData, {
                headers: { 'Content-Type': 'multipart/form-data' },
            });

            navigation.navigate('MyCommandes');
        } catch (err) {
            setError('Erreur lors de la création de la commande');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <ScrollView style={styles.container}>
            <Surface style={styles.surface} elevation={2}>
                <Title>{service ? `Commander : ${service.nom}` : 'Nouvelle demande de service'}</Title>

                <TextInput
                    label="Description de votre besoin"
                    value={description}
                    onChangeText={setDescription}
                    mode="outlined"
                    multiline
                    numberOfLines={5}
                    style={styles.input}
                    placeholder="Décrivez précisément ce dont vous avez besoin..."
                />

                <Text style={styles.label}>Ajouter une photo (Optionnel)</Text>
                <View style={styles.imageActions}>
                    <Button icon="camera" mode="outlined" onPress={takePhoto} style={styles.imageButton}>
                        Prendre une photo
                    </Button>
                    <Button icon="image" mode="outlined" onPress={pickImage} style={styles.imageButton}>
                        Galerie
                    </Button>
                </View>

                {image && (
                    <View style={styles.imagePreviewContainer}>
                        <Image source={{ uri: image }} style={styles.imagePreview} />
                        <IconButton
                            icon="close-circle"
                            size={30}
                            color="red"
                            style={styles.closeIcon}
                            onPress={() => setImage(null)}
                        />
                    </View>
                )}

                {error ? <HelperText type="error">{error}</HelperText> : null}

                <Button
                    mode="contained"
                    onPress={handleSubmit}
                    loading={loading}
                    disabled={loading}
                    style={styles.submitButton}
                >
                    Publier la demande
                </Button>
            </Surface>
        </ScrollView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#f5f5f5',
    },
    surface: {
        margin: 15,
        padding: 20,
        borderRadius: 15,
        backgroundColor: 'white',
    },
    input: {
        marginBottom: 15,
        textAlignVertical: 'top',
    },
    label: {
        fontWeight: 'bold',
        marginBottom: 10,
    },
    imageActions: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        marginBottom: 15,
    },
    imageButton: {
        flex: 0.48,
    },
    imagePreviewContainer: {
        position: 'relative',
        marginBottom: 20,
        alignItems: 'center',
    },
    imagePreview: {
        width: '100%',
        height: 200,
        borderRadius: 10,
    },
    closeIcon: {
        position: 'absolute',
        top: -10,
        right: -10,
        backgroundColor: 'white',
    },
    submitButton: {
        marginTop: 10,
        borderRadius: 8,
        paddingVertical: 5,
    },
});

export default CreateCommandeScreen;
