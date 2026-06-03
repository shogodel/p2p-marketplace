import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { 
  Container, 
  Box, 
  Typography, 
  CircularProgress,
  Button,
  Alert 
} from '@mui/material';
import { API_BASE_URL } from '../../config/api';

const EmailVerification = () => {
  const { token } = useParams();
  const navigate = useNavigate();
  const [status, setStatus] = useState('verifying');

  useEffect(() => {
    const verifyEmail = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/api/auth/verify-email/${token}`, {
          method: 'GET',
          headers: {
            'Content-Type': 'application/json'
          }
        });

        const data = await response.json();
        
        if (response.ok) {
          setStatus('success');
          setTimeout(() => navigate('/login'), 3000);
        } else {
          setStatus('error');
          console.error('Verification failed:', data.error);
        }
      } catch (error) {
        console.error('Verification error:', error);
        setStatus('error');
      }
    };

    verifyEmail();
  }, [token, navigate]);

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
        {status === 'verifying' && (
          <>
            <CircularProgress sx={{ color: '#C7A94A' }} />
            <Typography 
              sx={{ 
                mt: 2, 
                color: '#E5D0CC',
                textAlign: 'center' 
              }}
            >
              Verifying your email...
            </Typography>
          </>
        )}

        {status === 'success' && (
          <>
            <Alert 
              severity="success" 
              sx={{ 
                width: '100%',
                mb: 2,
                backgroundColor: 'rgba(46, 125, 50, 0.1)',
                color: '#C7A94A',
                '& .MuiAlert-icon': {
                  color: '#C7A94A'
                }
              }}
            >
              Email verified successfully! Redirecting to login...
            </Alert>
            <Typography 
              sx={{ 
                color: '#E5D0CC',
                mb: 3,
                textAlign: 'center'
              }}
            >
              Your account has been verified. You can now log in.
            </Typography>
            <Button
              variant="contained"
              onClick={() => navigate('/login')}
              sx={{
                bgcolor: '#C7A94A',
                color: '#1A0F1F',
                '&:hover': {
                  bgcolor: '#8B7335'
                }
              }}
            >
              Proceed to Login
            </Button>
          </>
        )}

        {status === 'error' && (
          <>
            <Alert 
              severity="error" 
              sx={{ 
                width: '100%',
                mb: 2 
              }}
            >
              Failed to verify email. Please try again or contact support.
            </Alert>
            <Button
              variant="contained"
              onClick={() => navigate('/')}
              sx={{
                bgcolor: '#C7A94A',
                color: '#1A0F1F',
                '&:hover': {
                  bgcolor: '#8B7335'
                }
              }}
            >
              Return to Home
            </Button>
          </>
        )}
      </Box>
    </Container>
  );
};

export default EmailVerification;