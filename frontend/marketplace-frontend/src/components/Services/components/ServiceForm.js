import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Box, 
  TextField, 
  Button, 
  Typography,
  Paper,
  Alert,
  CircularProgress 
} from '@mui/material';
import CategorySelector from './CategorySelector';

function ServiceForm() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    price: '',
    category: '',
    subcategory: ''
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const validateForm = () => {
    if (!formData.title || formData.title.length < 3) return "Title must be at least 3 characters";
    if (!formData.description || formData.description.length < 10) return "Description must be at least 10 characters";
    if (!formData.price || formData.price <= 0) return "Price must be greater than 0";
    if (!formData.category) return "Please select a category";
    if (!formData.subcategory) return "Please select a subcategory";
    return null;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const validationError = validateForm();
    if (validationError) {
      setError(validationError);
      return;
    }

    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/services', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify(formData)
      });

      if (response.ok) {
        navigate('/services');
      } else {
        const data = await response.json();
        setError(data.error || 'Failed to create service');
      }
    } catch (err) {
      setError('Network error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Paper sx={{ p: 4, maxWidth: 600, mx: 'auto', mt: 4 }}>
      <Typography variant="h4" gutterBottom>Create New Service</Typography>
      
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

      <Box component="form" onSubmit={handleSubmit}>
        <TextField
          fullWidth
          label="Title"
          value={formData.title}
          onChange={(e) => setFormData({...formData, title: e.target.value})}
          margin="normal"
          required
        />
        
        <TextField
          fullWidth
          multiline
          rows={4}
          label="Description"
          value={formData.description}
          onChange={(e) => setFormData({...formData, description: e.target.value})}
          margin="normal"
          required
        />
        
        <TextField
          fullWidth
          type="number"
          label="Price"
          value={formData.price}
          onChange={(e) => setFormData({...formData, price: e.target.value})}
          margin="normal"
          required
        />

        <CategorySelector
          category={formData.category}
          subcategory={formData.subcategory}
          onChange={(field, value) => setFormData({...formData, [field]: value})}
        />

        <Button
          type="submit"
          variant="contained"
          fullWidth
          sx={{ mt: 3 }}
          disabled={loading}
        >
          {loading ? <CircularProgress size={24} /> : 'Create Service'}
        </Button>
      </Box>
    </Paper>
  );
}

export default ServiceForm;