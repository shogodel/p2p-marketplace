import React from 'react';
import { useLocation } from 'react-router-dom';
import { Container, Box, Typography, Alert } from '@mui/material';
import EmailIcon from '@mui/icons-material/Email';

const RegistrationSuccess = () => {
  const location = useLocation();
  const { message, email } = location.state || {};

  return (
    <Container maxWidth="sm">
      <Box 
        sx={{ 
          mt: 8, 
          display: 'flex', 
          flexDirection: 'column', 
          alignItems: 'center',
          bgcolor: 'rgba(26, 15, 31, 0.95)',
          p: 4,
          borderRadius: 2,
          border: '1px solid rgba(199, 169, 74, 0.2)'
        }}
      >
        <EmailIcon sx={{ fontSize: 48, color: '#C7A94A', mb: 2 }} />
        <Typography 
          variant="h4" 
          sx={{ 
            color: '#C7A94A',
            mb: 3,
            textAlign: 'center',
            fontFamily: 'Cinzel, serif'
          }}
        >
          Check Your Email
        </Typography>
        <Alert 
          severity="success" 
          sx={{ 
            width: '100%',
            mb: 3,
            backgroundColor: 'rgba(46, 125, 50, 0.1)',
            color: '#C7A94A',
            '& .MuiAlert-icon': {
              color: '#C7A94A'
            }
          }}
        >
          {message}
        </Alert>
        <Typography 
          sx={{ 
            color: '#E5D0CC',
            textAlign: 'center',
            mb: 2
          }}
        >
          We've sent a verification link to:
        </Typography>
        <Typography 
          variant="h6" 
          sx={{ 
            color: '#C7A94A',
            mb: 3,
            fontFamily: 'monospace'
          }}
        >
          {email}
        </Typography>
        <Typography 
          sx={{ 
            color: '#E5D0CC',
            textAlign: 'center',
            opacity: 0.8,
            fontSize: '0.9rem'
          }}
        >
          If you don't see the email, please check your spam folder.
        </Typography>
      </Box>
    </Container>
  );
};

export default RegistrationSuccess;