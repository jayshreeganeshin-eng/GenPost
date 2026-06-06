import axios, { AxiosInstance, AxiosError, InternalAxiosRequestConfig } from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const WS_BASE_URL = process.env.NEXT_PUBLIC_WS_URL || 'ws://localhost:8000';

class ApiService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor for auth token
    this.client.interceptors.request.use(
      (config: InternalAxiosRequestConfig) => {
        const token = this.getToken();
        if (token && config.headers) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          this.handleUnauthorized();
        }
        return Promise.reject(error);
      }
    );
  }

  private getToken(): string | null {
    if (typeof window === 'undefined') return null;
    return localStorage.getItem('genpost-token');
  }

  private handleUnauthorized(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('genpost-token');
      window.location.href = '/login';
    }
  }

  // Auth endpoints
  async login(username: string, password: string) {
    const response = await this.client.post('/api/v1/auth/token', null, {
      params: { username, password },
    });
    const { access_token } = response.data;
    localStorage.setItem('genpost-token', access_token);
    return response.data;
  }

  async register(username: string, email: string, password: string) {
    const response = await this.client.post('/api/v1/auth/register', null, {
      params: { username, email, password },
    });
    return response.data;
  }

  async getCurrentUser() {
    const response = await this.client.get('/api/v1/auth/me');
    return response.data;
  }

  logout() {
    localStorage.removeItem('genpost-token');
  }

  // Content generation endpoints
  async generateContent(topic: string, platform: string, tone?: string, language?: string) {
    const response = await this.client.post('/api/v1/content/generate', null, {
      params: { topic, platform, tone, language },
    });
    return response.data;
  }

  async generateBatchContent(count: number, topic: string, platforms: string[]) {
    const response = await this.client.post('/api/v1/content/generate/batch', {
      count,
      topic,
      platforms,
    });
    return response.data;
  }

  async generateVideoScript(topic: string, duration: number = 30) {
    const response = await this.client.post('/api/v1/content/video/script', null, {
      params: { topic, duration },
    });
    return response.data;
  }

  async generateImagePrompt(topic: string, style?: string) {
    const response = await this.client.post('/api/v1/content/image/prompt', null, {
      params: { topic, style },
    });
    return response.data;
  }

  // Post endpoints
  async createPost(content: string, platform: string, mediaUrls?: string[], scheduleTime?: string) {
    const response = await this.client.post('/api/v1/posts/create', {
      content,
      platform,
      media_urls: mediaUrls,
      schedule_time: scheduleTime,
    });
    return response.data;
  }

  async publishPost(postId: string) {
    const response = await this.client.post(`/api/v1/posts/publish/${postId}`);
    return response.data;
  }

  async listPosts(platform?: string, status?: string, limit: number = 50, offset: number = 0) {
    const response = await this.client.get('/api/v1/posts', {
      params: { platform, status, limit, offset },
    });
    return response.data;
  }

  async deletePost(postId: string) {
    const response = await this.client.delete(`/api/v1/posts/${postId}`);
    return response.data;
  }

  // Scheduler endpoints
  async createScheduledJob(jobType: string, schedule: string, config: any) {
    const response = await this.client.post('/api/v1/scheduler/jobs', {
      job_type: jobType,
      schedule,
      config,
    });
    return response.data;
  }

  async listScheduledJobs() {
    const response = await this.client.get('/api/v1/scheduler/jobs');
    return response.data;
  }

  async deleteScheduledJob(jobId: string) {
    const response = await this.client.delete(`/api/v1/scheduler/jobs/${jobId}`);
    return response.data;
  }

  async createWorkflow(name: string, steps: any[], trigger: any) {
    const response = await this.client.post('/api/v1/scheduler/workflows', {
      name,
      steps,
      trigger,
    });
    return response.data;
  }

  // Analytics endpoints
  async getAnalyticsOverview() {
    const response = await this.client.get('/api/v1/analytics/overview');
    return response.data;
  }

  async getPlatformAnalytics(platform: string, startDate: string, endDate: string) {
    const response = await this.client.get('/api/v1/analytics/platforms', {
      params: { platform, start_date: startDate, end_date: endDate },
    });
    return response.data;
  }

  async getPostAnalytics(postId: string) {
    const response = await this.client.get(`/api/v1/analytics/posts/${postId}`);
    return response.data;
  }

  // Platform endpoints
  async listPlatforms() {
    const response = await this.client.get('/api/v1/platforms');
    return response.data;
  }

  async connectPlatform(platform: string, credentials: any) {
    const response = await this.client.post(`/api/v1/platforms/${platform}/connect`, credentials);
    return response.data;
  }

  async disconnectPlatform(platform: string) {
    const response = await this.client.delete(`/api/v1/platforms/${platform}/disconnect`);
    return response.data;
  }

  // Tier endpoints
  async getTiers() {
    const response = await this.client.get('/api/v1/tiers');
    return response.data;
  }

  // Health check
  async healthCheck() {
    const response = await this.client.get('/api/v1/health');
    return response.data;
  }
}

export const apiService = new ApiService();
export default apiService;
