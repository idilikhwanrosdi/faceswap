/**
 * API client for FaceSwap backend
 */
import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const API_PREFIX = '/api/v1';

export const api = axios.create({
  baseURL: `${API_URL}${API_PREFIX}`,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor for token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem('refresh_token');
        const response = await axios.post(`${API_URL}${API_PREFIX}/auth/refresh`, {
          refresh_token: refreshToken,
        });

        const { access_token } = response.data;
        localStorage.setItem('access_token', access_token);

        originalRequest.headers.Authorization = `Bearer ${access_token}`;
        return api(originalRequest);
      } catch (refreshError) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

// Auth API
export const authApi = {
  register: (data: { email: string; username: string; password: string; full_name?: string }) =>
    api.post('/auth/register', data),

  login: (data: { username: string; password: string }) =>
    api.post('/auth/login', new URLSearchParams(data), {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    }),

  logout: () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  },
};

// Projects API
export const projectsApi = {
  list: (params?: { skip?: number; limit?: number }) =>
    api.get('/projects', { params }),

  create: (data: { name: string; description?: string }) =>
    api.post('/projects', data),

  get: (id: number) =>
    api.get(`/projects/${id}`),

  update: (id: number, data: { name?: string; description?: string }) =>
    api.put(`/projects/${id}`, data),

  delete: (id: number) =>
    api.delete(`/projects/${id}`),
};

// Jobs API
export const jobsApi = {
  list: (params?: { skip?: number; limit?: number; project_id?: number; status_filter?: string }) =>
    api.get('/jobs', { params }),

  get: (id: number) =>
    api.get(`/jobs/${id}`),

  createExtract: (data: any) =>
    api.post('/jobs/extract', data),

  createTrain: (data: any) =>
    api.post('/jobs/train', data),

  createConvert: (data: any) =>
    api.post('/jobs/convert', data),

  cancel: (id: number) =>
    api.post(`/jobs/${id}/cancel`),
};

// Files API
export const filesApi = {
  upload: (projectId: number, folder: string, files: File[]) => {
    const formData = new FormData();
    files.forEach((file) => formData.append('files', file));

    return api.post(`/files/upload/${projectId}/${folder}`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  list: (projectId: number, folder: string) =>
    api.get(`/files/list/${projectId}/${folder}`),

  delete: (projectId: number, folder: string, filename: string) =>
    api.delete(`/files/delete/${projectId}/${folder}/${filename}`),
};

// WebSocket connection
export const createWebSocket = (jobId: number): WebSocket => {
  const wsUrl = API_URL.replace('http', 'ws');
  return new WebSocket(`${wsUrl}/ws/jobs/${jobId}`);
};
