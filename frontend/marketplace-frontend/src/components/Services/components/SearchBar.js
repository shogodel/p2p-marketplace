import React, { useState } from 'react';
import { Box, TextField, Button } from '@mui/material';

const SearchBar = ({ onSearch }) => {
  const [searchCriteria, setSearchCriteria] = useState({
    query: '',
    minPrice: '',
    maxPrice: '',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setSearchCriteria(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSearch(searchCriteria);
  };

  return (
    <Box component="form" onSubmit={handleSubmit} sx={{ mb: 3 }}>
      <Box sx={{ display: 'flex', gap: 2 }}>
        <TextField
          name="query"
          label="Search services"
          value={searchCriteria.query}
          onChange={handleChange}
          size="small"
        />
        <TextField
          name="minPrice"
          label="Min Price"
          type="number"
          value={searchCriteria.minPrice}
          onChange={handleChange}
          size="small"
        />
        <TextField
          name="maxPrice"
          label="Max Price"
          type="number"
          value={searchCriteria.maxPrice}
          onChange={handleChange}
          size="small"
        />
        <Button type="submit" variant="contained">
          Search
        </Button>
      </Box>
    </Box>
  );
};

export default SearchBar;