import React from 'react';
import { 
  Grid, 
  Card, 
  CardContent, 
  Typography, 
  Box, 
  Button,
  Container 
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { CATEGORIES } from '../../utils/categories';

function CategoryDisplay() {
  const navigate = useNavigate();

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom align="center">
        Browse Categories
      </Typography>
      
      <Grid container spacing={3}>
        {Object.entries(CATEGORIES).map(([category, subcategories]) => (
          <Grid item xs={12} sm={6} md={4} key={category}>
            <Card sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  {category}
                </Typography>
                <Box component="ul" sx={{ pl: 2, mb: 2 }}>
                  {subcategories.slice(0, 4).map((sub) => (
                    <Typography 
                      component="li" 
                      key={sub}
                      variant="body2"
                      sx={{ mb: 1 }}
                    >
                      {sub}
                    </Typography>
                  ))}
                </Box>
                <Box sx={{ mt: 'auto' }}>
                  <Button
                    fullWidth
                    variant="outlined"
                    onClick={() => navigate(`/services?category=${encodeURIComponent(category)}`)}
                  >
                    View All {category}
                  </Button>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
}

export default CategoryDisplay;