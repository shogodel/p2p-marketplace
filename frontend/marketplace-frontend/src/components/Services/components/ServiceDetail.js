import React, { useState, useEffect } from 'react';
import { 
  Box, 
  Typography, 
  Paper, 
  Grid, 
  Chip,
  Button,
  CircularProgress,
  Alert
} from '@mui/material';
import { useParams, useNavigate } from 'react-router-dom';
import ServiceReviews from './ServiceReviews';

function ServiceDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [service, setService] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [reviews, setReviews] = useState([]);

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this service?')) {
      try {
        const response = await fetch(`http://localhost:5000/services/${id}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        });
        if (response.ok) {
          navigate('/services');
        }
      } catch (err) {
        setError('Failed to delete service');
      }
    }
  };

  useEffect(() => {
    const fetchService = async () => {
      try {
        const response = await fetch(`http://localhost:5000/services/${id}`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        });
        
        if (!response.ok) throw new Error('Service not found');
        
        const data = await response.json();
        setService(data);
        setReviews(data.reviews || []);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchService();
  }, [id]);

  if (loading) return <CircularProgress />;
  if (error) return <Alert severity="error">{error}</Alert>;
  if (!service) return <Alert severity="info">Service not found</Alert>;

  return (
    <Paper sx={{ p: 4, maxWidth: 800, mx: 'auto', mt: 4 }}>
      <Grid container spacing={3}>
        <Grid item xs={12}>
          <Typography variant="h4">{service?.title}</Typography>
          <Box sx={{ mt: 1 }}>
            <Chip label={service?.category} sx={{ mr: 1 }} />
            <Chip label={service?.subcategory} />
          </Box>
        </Grid>

        <Grid item xs={12}>
          <Typography variant="h6" color="primary">
            ${service?.price}
          </Typography>
        </Grid>

        <Grid item xs={12}>
          <Typography variant="body1">{service?.description}</Typography>
        </Grid>

        <Grid item xs={12}>
          <Box sx={{ display: 'flex', gap: 2 }}>
            <Button
              variant="contained"
              onClick={() => navigate(`/services/${id}/edit`)}
            >
              Edit Service
            </Button>
            <Button
              variant="outlined"
              color="error"
              onClick={handleDelete}
            >
              Delete Service
            </Button>
          </Box>
        </Grid>

        <Grid item xs={12}>
          <ServiceReviews serviceId={id} reviews={reviews} />
        </Grid>
      </Grid>
    </Paper>
  );
}

export default ServiceDetail;