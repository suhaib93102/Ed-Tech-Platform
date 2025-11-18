import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const solveQuestion = async (data) => {
  const formData = new FormData();
  
  if (data.image) {
    formData.append('image', data.image);
  } else if (data.text) {
    return api.post('/solve/', { text: data.text, max_results: data.max_results || 5 });
  }
  
  formData.append('max_results', data.max_results || 5);
  
  return api.post('/solve/', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
};

export const checkHealth = async () => {
  return api.get('/health/');
};

export const checkServiceStatus = async () => {
  return api.get('/status/');
};

export default api;
