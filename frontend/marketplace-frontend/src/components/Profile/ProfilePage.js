import React, { useState, useEffect, useCallback } from 'react';
import { 
    Box, 
    Container, 
    Typography, 
    Avatar, 
    Tabs, 
    Tab, 
    styled 
} from '@mui/material';
import { useAuth } from '../../context/AuthContext';
import axios from 'axios';

const ProfileContainer = styled(Box)(({ theme }) => ({
    background: 'linear-gradient(135deg, #1a0f2e 0%, #2C0A2F 100%)',
    minHeight: '100vh',
    padding: theme.spacing(4)
}));

const ProfileCard = styled(Box)(({ theme }) => ({
    background: 'rgba(255, 255, 255, 0.05)',
    backdropFilter: 'blur(10px)',
    borderRadius: '20px',
    border: '1px solid rgba(199, 169, 74, 0.3)',
    padding: theme.spacing(3),
    marginTop: theme.spacing(4)
}));

function ProfilePage() {
    const { user } = useAuth();
    const [activeTab, setActiveTab] = useState(0);
    const [profileData, setProfileData] = useState(null);

    const fetchProfileData = useCallback(async () => {
        try {
            const response = await axios.get(`/api/users/${user.id}/profile`);
            setProfileData(response.data);
        } catch (error) {
            console.error('Error fetching profile:', error);
        }
    }, [user.id]); // Added user.id as dependency

    useEffect(() => {
        fetchProfileData();
    }, [fetchProfileData]);

    return (
        <ProfileContainer>
            <Container maxWidth="lg">
                <ProfileCard>
                    <Box sx={{ display: 'flex', alignItems: 'center', mb: 4 }}>
                        <Avatar 
                            src={profileData?.avatar_url} 
                            sx={{ width: 120, height: 120 }}
                        />
                        <Box sx={{ ml: 3 }}>
                            <Typography variant="h4" color="#E5D0CC">
                                {profileData?.username}
                            </Typography>
                            <Typography variant="subtitle1" color="#C7A94A">
                                Mystical Practitioner
                            </Typography>
                        </Box>
                    </Box>

                    <Tabs 
                        value={activeTab} 
                        onChange={(e, newValue) => setActiveTab(newValue)}
                        sx={{ borderBottom: 1, borderColor: 'rgba(199, 169, 74, 0.3)' }}
                    >
                        <Tab label="Services" />
                        <Tab label="Reviews" />
                        <Tab label="Settings" />
                    </Tabs>
                </ProfileCard>
            </Container>
        </ProfileContainer>
    );
}

export default ProfilePage;