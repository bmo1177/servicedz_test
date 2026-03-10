import React from 'react';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import HomeScreen from '../screens/Demandeur/HomeScreen';
import MyCommandesScreen from '../screens/Demandeur/MyCommandesScreen';
import ProfileScreen from '../screens/Demandeur/ProfileScreen';
import CreateCommandeScreen from '../screens/Demandeur/CreateCommandeScreen';

const Tab = createBottomTabNavigator();

const DemandeurTabs = () => {
    return (
        <Tab.Navigator
            screenOptions={({ route }) => ({
                tabBarIcon: ({ focused, color, size }) => {
                    let iconName;

                    if (route.name === 'Home') {
                        iconName = focused ? 'home' : 'home-outline';
                    } else if (route.name === 'MyCommandes') {
                        iconName = focused ? 'clipboard-text' : 'clipboard-text-outline';
                    } else if (route.name === 'CreateCommande') {
                        iconName = focused ? 'plus-circle' : 'plus-circle-outline';
                    } else if (route.name === 'Profile') {
                        iconName = focused ? 'account' : 'account-outline';
                    }

                    return <MaterialCommunityIcons name={iconName} size={size} color={color} />;
                },
                tabBarActiveTintColor: '#6200ee',
                tabBarInactiveTintColor: 'gray',
                headerShown: true,
            })}
        >
            <Tab.Screen
                name="Home"
                component={HomeScreen}
                options={{ title: 'Accueil' }}
            />
            <Tab.Screen
                name="CreateCommande"
                component={CreateCommandeScreen}
                options={{ title: 'Commander' }}
            />
            <Tab.Screen
                name="MyCommandes"
                component={MyCommandesScreen}
                options={{ title: 'Mes Commandes' }}
            />
            <Tab.Screen
                name="Profile"
                component={ProfileScreen}
                options={{ title: 'Mon Profil' }}
            />
        </Tab.Navigator>
    );
};

export default DemandeurTabs;
