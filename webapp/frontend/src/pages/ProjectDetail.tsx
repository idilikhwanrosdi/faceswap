import { useParams } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { projectsApi, jobsApi } from '../lib/api';
import { useState } from 'react';

export default function ProjectDetail() {
  const { id } = useParams<{ id: string }>();
  const [activeTab, setActiveTab] = useState('overview');

  const { data: project } = useQuery({
    queryKey: ['project', id],
    queryFn: () => projectsApi.get(Number(id)),
  });

  const { data: jobs } = useQuery({
    queryKey: ['jobs', id],
    queryFn: () => jobsApi.list({ project_id: Number(id) }),
  });

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900 dark:text-white">
          {project?.data?.name}
        </h2>
        <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
          {project?.data?.description}
        </p>
      </div>

      <div className="border-b border-gray-200 dark:border-gray-700">
        <nav className="-mb-px flex space-x-8">
          {['overview', 'extract', 'train', 'convert'].map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`${
                activeTab === tab
                  ? 'border-indigo-500 text-indigo-600 dark:text-indigo-400'
                  : 'border-transparent text-gray-500 dark:text-gray-400'
              } whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm capitalize`}
            >
              {tab}
            </button>
          ))}
        </nav>
      </div>

      {activeTab === 'overview' && (
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-4">
            Recent Jobs
          </h3>
          <div className="space-y-2">
            {jobs?.data?.map((job: any) => (
              <div
                key={job.id}
                className="flex items-center justify-between p-3 bg-gray-50 dark:bg-gray-700 rounded"
              >
                <div>
                  <p className="font-medium text-gray-900 dark:text-white">{job.name}</p>
                  <p className="text-sm text-gray-500 dark:text-gray-400">{job.job_type}</p>
                </div>
                <span
                  className={`px-2 py-1 text-xs rounded ${
                    job.status === 'completed'
                      ? 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
                      : job.status === 'running'
                      ? 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200'
                      : 'bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-200'
                  }`}
                >
                  {job.status}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {activeTab === 'extract' && (
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-4">
            Extract Faces
          </h3>
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-4">
            Extract faces from source images or videos to prepare for training.
          </p>
          <button className="px-4 py-2 bg-indigo-600 text-white rounded-md hover:bg-indigo-700">
            Start Extraction
          </button>
        </div>
      )}

      {activeTab === 'train' && (
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-4">
            Train Model
          </h3>
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-4">
            Train a face swap model using extracted faces.
          </p>
          <button className="px-4 py-2 bg-indigo-600 text-white rounded-md hover:bg-indigo-700">
            Start Training
          </button>
        </div>
      )}

      {activeTab === 'convert' && (
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-4">
            Convert Faces
          </h3>
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-4">
            Apply the trained model to swap faces in images or videos.
          </p>
          <button className="px-4 py-2 bg-indigo-600 text-white rounded-md hover:bg-indigo-700">
            Start Conversion
          </button>
        </div>
      )}
    </div>
  );
}
