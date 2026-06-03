import React, { useState } from 'react';
import { 
  Box, 
  Rating, 
  TextField, 
  Button, 
  Typography, 
  List, 
  ListItem,
  Alert,
  CircularProgress 
} from '@mui/material';

function ServiceReviews({ serviceId, reviews, onReviewAdded }) {
  const [rating, setRating] = useState(0);
  const [comment, setComment] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmitReview = async () => {
    if (rating === 0) {
      setError('Please select a rating');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch(`http://localhost:5000/services/${serviceId}/reviews`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({ rating, comment })
      });

      if (response.ok) {
        setRating(0);
        setComment('');
        onReviewAdded && onReviewAdded();
      } else {
        const data = await response.json();
        setError(data.error || 'Failed to submit review');
      }
    } catch (err) {
      setError('Network error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box>
      <Typography variant="h6" gutterBottom>Reviews</Typography>
      
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>
      )}
      
      <Box sx={{ mb: 3 }}>
        <Rating
          value={rating}
          onChange={(_, value) => setRating(value)}
          disabled={loading}
        />
        <TextField
          fullWidth
          multiline
          rows={3}
          value={comment}
          onChange={(e) => setComment(e.target.value)}
          placeholder="Write your review..."
          sx={{ mt: 1 }}
          disabled={loading}
        />
        <Button
          variant="contained"
          onClick={handleSubmitReview}
          sx={{ mt: 1 }}
          disabled={loading || rating === 0}
        >
          {loading ? <CircularProgress size={24} /> : 'Submit Review'}
        </Button>
      </Box>

      <List>
        {reviews.map((review) => (
          <ListItem key={review.id} divider>
            <Box>
              <Rating value={review.rating} readOnly />
              <Typography>{review.comment}</Typography>
              <Typography variant="caption" color="text.secondary">
                {new Date(review.created_at).toLocaleDateString()}
              </Typography>
            </Box>
          </ListItem>
        ))}
      </List>
    </Box>
  );
}

export default ServiceReviews;