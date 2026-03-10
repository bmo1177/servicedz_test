import React from 'react';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import DashboardScreen from '../screens/Prestataire/DashboardScreen';
import ServicesScreen from '../screens/Prestataire/ServicesScreen';
import JobsScreen from '../screens/Prestataire/JobsScreen';
import ProfileScreen from '../screens/Prestataire/ProfileScreen';

const Tab = createBottomTabNavigator();

const PrestataireTabs = () => {
    return (
        <Tab.Navigator
            screenOptions={({ route }) => ({
                tabBarIcon: ({ focused, color, size }) => {
                    let iconName;

                    if (route.name === 'Dashboard') {
                        iconName = focused ? 'view-dashboard' : 'view-dashboard-outline';
                    } else if (route.name === 'Services') {
                        iconName = focused ? 'tools' : 'hammer-wrench';
                    } else if (route.name === 'Jobs') {
                        iconName = focused ? 'briefcase' : 'briefcase-outline';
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
                name="Dashboard"
                component={DashboardScreen}
                options={{ title: 'Tableau de Bord' }}
            />
            <Tab.Screen
                name="Services"
                component={ServicesScreen}
                options={{ title: 'Mes Services' }}
            />
            <Tab.Screen
                name="Jobs"
                component={JobsScreen}
                options={{ title: 'Jobs' }}
            />
            <Tab.Screen
                name="Profile"
                component={ProfileScreen}
                options={{ title: 'Mon Profil' }}
            />
        </Tab.Navigator>
    );
};

export default PrestataireTabs;
