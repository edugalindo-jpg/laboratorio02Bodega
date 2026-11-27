import apiClient from "./apiClient";

export const productService = {
  list: async (categoryId) => {
    const response = await apiClient.get("/products/", {
      params: categoryId ? { category: categoryId } : {},
    });
    return response.data;
  },

  getById: async (id) => {
    const response = await apiClient.get(`/products/${id}/`);
    return response.data;
  },

  create: async (data) => {
    const formData = new FormData();
    formData.append("name", data.name);
    formData.append("description", data.description);
    formData.append("price", data.price);
    formData.append("stock", data.stock);
    formData.append("category_id", data.categoryId);
    if (data.image) {
      formData.append("image", data.image);
    }
    const response = await apiClient.post("/products/", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    return response.data;
  },

  update: async (id, data) => {
    const formData = new FormData();
    formData.append("name", data.name);
    formData.append("description", data.description);
    formData.append("price", data.price);
    formData.append("stock", data.stock);
    formData.append("category_id", data.categoryId);
    if (data.image) {
      formData.append("image", data.image);
    }
    const response = await apiClient.put(`/products/${id}/`, formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    return response.data;
  },

  remove: async (id) => {
    const response = await apiClient.delete(`/products/${id}/`);
    return response.data;
  },
};
