/**
 * TypeScript type definitions
 */

export interface User {
  id: number;
  email: string;
  username: string;
  full_name?: string;
  is_active: boolean;
  is_superuser: boolean;
  created_at: string;
  updated_at: string;
}

export interface Project {
  id: number;
  name: string;
  description?: string;
  owner_id: number;
  source_dir?: string;
  destination_dir?: string;
  alignments_dir?: string;
  model_dir?: string;
  output_dir?: string;
  created_at: string;
  updated_at: string;
}

export enum JobType {
  EXTRACT = 'extract',
  TRAIN = 'train',
  CONVERT = 'convert',
}

export enum JobStatus {
  PENDING = 'pending',
  RUNNING = 'running',
  COMPLETED = 'completed',
  FAILED = 'failed',
  CANCELLED = 'cancelled',
}

export interface Job {
  id: number;
  name: string;
  description?: string;
  job_type: JobType;
  status: JobStatus;
  celery_task_id?: string;
  user_id: number;
  project_id: number;
  config: any;
  progress: number;
  current_step?: string;
  total_steps?: number;
  result_path?: string;
  error_message?: string;
  started_at?: string;
  completed_at?: string;
  created_at: string;
  updated_at: string;
}

export interface FileInfo {
  name: string;
  path: string;
  size: number;
  modified?: number;
}

export interface WebSocketMessage {
  type: 'status' | 'progress' | 'completed';
  job_id: number;
  status?: string;
  progress?: number;
  current_step?: string;
  timestamp?: string;
  result?: any;
}
