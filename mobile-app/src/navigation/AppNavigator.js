import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createStackNavigator } from '@react-navigation/stack';
import { useAuth } from '../context/AuthContext';
import AuthStack from './AuthStack';
import DemandeurTabs from './DemandeurTabs';
import PrestataireTabs from './PrestataireTabs';
import { AdminHome } from '../screens/HomePlaceholders';
import { ActivityIndicator, View } from 'react-native';

const Stack = createStackNavigator();

const AppNavigator = () => {
    const { user, loading } = useAuth();

    if (loading) {
        return (
            <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
                <ActivityIndicator size="large" color="#6200ee" />
            </View>
        );
    }

    return (
        <NavigationContainer>
            <Stack.Navigator screenOptions={{ headerShown: false }}>
                {!user ? (
                    <Stack.Screen name="Auth" component={AuthStack} />
                ) : (
                    <>
                        {user.role === 'demandeur' && (
                            <Stack.Screen name="DemandeurMain" component={DemandeurTabs} />
                        )}
                        {user.role === 'prestataire' && (
                            <Stack.Screen name="PrestataireMain" component={PrestataireTabs} />
                        )}
                        {user.role === 'admin' && (
                            <Stack.Screen name="AdminHome" component={AdminHome} />
                        )}
                    </>
                )}
            </Stack.Navigator>
        </NavigationContainer>
    );
};

export default AppNavigator;
