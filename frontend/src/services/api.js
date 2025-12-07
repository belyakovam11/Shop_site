// Базовый файл API - будет дополняться позже
const API_URL = 'http://localhost:8000/api';

export const productAPI = {
  getProducts: () => fetch(`${API_URL}/products/`).then(res => res.json()),
  getProduct: (id) => fetch(`${API_URL}/products/${id}/`).then(res => res.json()),
};

export default {
  API_URL,
};