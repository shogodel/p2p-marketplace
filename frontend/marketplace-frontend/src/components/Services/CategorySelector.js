import React from 'react';
import { FormControl, InputLabel, Select, MenuItem } from '@mui/material';
import { CATEGORIES } from '../../utils/categories';

function CategorySelector({ category, subcategory, onChange }) {
  const handleCategoryChange = (event) => {
    onChange('category', event.target.value);
    onChange('subcategory', ''); // Reset subcategory when category changes
  };

  return (
    <>
      <FormControl fullWidth margin="normal">
        <InputLabel>Category</InputLabel>
        <Select
          value={category}
          onChange={handleCategoryChange}
          required
        >
          {Object.keys(CATEGORIES).map((cat) => (
            <MenuItem key={cat} value={cat}>
              {cat}
            </MenuItem>
          ))}
        </Select>
      </FormControl>

      <FormControl fullWidth margin="normal">
        <InputLabel>Subcategory</InputLabel>
        <Select
          value={subcategory}
          onChange={(e) => onChange('subcategory', e.target.value)}
          disabled={!category}
          required
        >
          {category && CATEGORIES[category]?.map((sub) => (
            <MenuItem key={sub} value={sub}>
              {sub}
            </MenuItem>
          ))}
        </Select>
      </FormControl>
    </>
  );
}

export default CategorySelector;