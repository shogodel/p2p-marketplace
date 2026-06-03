import React from 'react';
import { 
  Container, 
  Typography, 
  Box, 
  Paper,
  Divider
} from '@mui/material';

const TermsOfService = () => {
  return (
    <Container maxWidth="md">
      <Box sx={{ py: 8 }}>
        <Paper 
          elevation={3} 
          sx={{ 
            p: 4,
            backgroundColor: 'rgba(26, 15, 31, 0.95)',
            border: '1px solid rgba(199, 169, 74, 0.2)',
            color: '#E5D0CC'
          }}
        >
          <Typography 
            variant="h3" 
            component="h1" 
            gutterBottom
            sx={{ 
              color: '#C7A94A',
              textAlign: 'center',
              fontFamily: 'Cinzel, serif',
              mb: 4
            }}
          >
            Terms of Service
          </Typography>
          <Divider 
            sx={{ 
              mb: 4, 
              borderColor: 'rgba(199, 169, 74, 0.2)',
              '&::before, &::after': {
                borderColor: 'rgba(199, 169, 74, 0.2)',
              }
            }} 
          />
          <Box sx={{ '& > *': { mb: 3 } }}>
            {/* Content will be added here */}
          </Box>
        </Paper>
      </Box>
    </Container>
  );
};

export default TermsOfService;