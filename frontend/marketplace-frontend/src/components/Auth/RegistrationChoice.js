import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Button, Container, Typography, Paper } from '@mui/material';

const RegistrationChoice = () => {
  const navigate = useNavigate();

  return (
    <Container maxWidth="md">
      <Box sx={{ 
        mt: 8, 
        display: 'flex', 
        gap: 4, 
        justifyContent: 'center' 
      }}>
        <Paper elevation={3} sx={{ p: 4, width: '45%' }}>
          <Typography variant="h5" gutterBottom>
            Looking for Services?
          </Typography>
          <Button
            fullWidth
            variant="contained"
            onClick={() => navigate('/register/seeker')}
          >
            Register as Service Seeker
          </Button>
        </Paper>

        <Paper elevation={3} sx={{ p: 4, width: '45%' }}>
          <Typography variant="h5" gutterBottom>
            Want to Provide Services?
          </Typography>
          <Button
            fullWidth
            variant="contained"
            color="secondary"
            onClick={() => navigate('/register/provider')}
          >
            Register as Service Provider
          </Button>
        </Paper>
      </Box>
    </Container>
  );
};

export default RegistrationChoice;