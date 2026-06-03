import React from 'react';
import { Box, Container, Grid, Typography, Link, IconButton } from '@mui/material';
import { Facebook, Twitter, Instagram, LinkedIn } from '@mui/icons-material';

function Footer() {
  return (
    <Box sx={{ 
      bgcolor: '#1A0F1F', 
      color: '#E5D0CC',
      borderTop: '1px solid rgba(199, 169, 74, 0.3)',
      py: 6 
    }}>
      <Container maxWidth="lg">
        <Grid container spacing={4}>
          <Grid item xs={12} md={4}>
            <Typography variant="h6" color="#C7A94A" gutterBottom>
              Mystic Marketplace
            </Typography>
            <Typography variant="body2" mb={2}>
              Your gateway to spiritual enlightenment and personal growth.
            </Typography>
            <Box>
              <IconButton color="inherit" aria-label="Facebook">
                <Facebook />
              </IconButton>
              <IconButton color="inherit" aria-label="Twitter">
                <Twitter />
              </IconButton>
              <IconButton color="inherit" aria-label="Instagram">
                <Instagram />
              </IconButton>
              <IconButton color="inherit" aria-label="LinkedIn">
                <LinkedIn />
              </IconButton>
            </Box>
          </Grid>
          <Grid item xs={12} md={4}>
            <Typography variant="h6" color="#C7A94A" gutterBottom>
              Quick Links
            </Typography>
            <Link href="/about" color="inherit" display="block" mb={1}>About Us</Link>
            <Link href="/services" color="inherit" display="block" mb={1}>Services</Link>
            <Link href="/contact" color="inherit" display="block" mb={1}>Contact</Link>
            <Link href="/faq" color="inherit" display="block">FAQ</Link>
          </Grid>
          <Grid item xs={12} md={4}>
            <Typography variant="h6" color="#C7A94A" gutterBottom>
              Contact Us
            </Typography>
            <Typography variant="body2" mb={1}>
              Email: support@mysticmarket.com
            </Typography>
            <Typography variant="body2" mb={1}>
              Phone: (555) 123-4567
            </Typography>
            <Typography variant="body2">
              Hours: Mon-Fri 9am-6pm EST
            </Typography>
          </Grid>
        </Grid>
      </Container>
    </Box>
  );
}

export default Footer;