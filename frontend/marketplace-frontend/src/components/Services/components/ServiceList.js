import React, { useState, useEffect } from 'react';
import { 
  Grid, 
  Card, 
  CardContent, 
  Typography, 
  Button, 
  Box,
  CircularProgress,
  Alert
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import SearchBar from './SearchBar';

function ServiceList() {
  const [services, setServices] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const fetchServices = async (searchParams = '') => {
    setLoading(true);
    try {
      const response = await fetch(`http://localhost:5000/services${searchParams}`, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      });
      if (!response.ok) throw new Error('Failed to fetch services');
      const data = await response.json();
      setServices(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchServices();
  }, []);

  const handleSearch = async (searchParams) => {
    const queryString = new URLSearchParams(searchParams).toString();
    await fetchServices(`/search?${queryString}`);
  };

  if (loading) return <CircularProgress />;
  if (error) return <Alert severity="error">{error}</Alert>;

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 3 }}>
        <Typography variant="h4">Services</Typography>
        <Button 
          variant="contained" 
          onClick={() => navigate('/services/new')}
        >
          Create Service
        </Button>
      </Box>

      <SearchBar onSearch={handleSearch} />

      <Grid container spacing={3}>
        {services.map((service) => (
          <Grid item xs={12} sm={6} md={4} key={service.id}>
            <Card>
              <CardContent>
                <Typography variant="h6">{service.title}</Typography>
                <Typography color="text.secondary">
                  ${service.price}
                </Typography>
                <Typography variant="body2" noWrap>
                  {service.description}
                </Typography>
                <Button 
                  onClick={() => navigate(`/services/${service.id}`)}
                  sx={{ mt: 2 }}
                >
                  View Details
                </Button>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}

export default ServiceList;