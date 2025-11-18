import { useParams } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useEffect, useState } from 'react';
import { jobsApi, createWebSocket } from '../lib/api';
import { WebSocketMessage } from '../types';

export default function JobDetail() {
  const { id } = useParams<{ id: string }>();
  const queryClient = useQueryClient();
  const [wsMessage, setWsMessage] = useState<WebSocketMessage | null>(null);

  const { data: job } = useQuery({
    queryKey: ['job', id],
    queryFn: () => jobsApi.get(Number(id)),
  });

  const cancelMutation = useMutation({
    mutationFn: () => jobsApi.cancel(Number(id)),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['job', id] });
    },
  });

  useEffect(() => {
    if (!id || job?.data?.status === 'completed' || job?.data?.status === 'failed') {
      return;
    }

    const ws = createWebSocket(Number(id));

    ws.onmessage = (event) => {
      const message = JSON.parse(event.data);
      setWsMessage(message);
      queryClient.invalidateQueries({ queryKey: ['job', id] });
    };

    return () => ws.close();
  }, [id, job?.data?.status]);

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white">
            {job?.data?.name}
          </h2>
          <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
            {job?.data?.description}
          </p>
        </div>
        {job?.data?.status === 'running' && (
          <button
            onClick={() => cancelMutation.mutate()}
            className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700"
          >
            Cancel Job
          </button>
        )}
      </div>

      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-4">
          <p className="text-sm text-gray-500 dark:text-gray-400">Status</p>
          <p className="mt-1 text-lg font-semibold text-gray-900 dark:text-white capitalize">
            {job?.data?.status}
          </p>
        </div>
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-4">
          <p className="text-sm text-gray-500 dark:text-gray-400">Type</p>
          <p className="mt-1 text-lg font-semibold text-gray-900 dark:text-white capitalize">
            {job?.data?.job_type}
          </p>
        </div>
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-4">
          <p className="text-sm text-gray-500 dark:text-gray-400">Progress</p>
          <p className="mt-1 text-lg font-semibold text-gray-900 dark:text-white">
            {wsMessage?.progress || job?.data?.progress || 0}%
          </p>
        </div>
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-4">
          <p className="text-sm text-gray-500 dark:text-gray-400">Created</p>
          <p className="mt-1 text-lg font-semibold text-gray-900 dark:text-white">
            {job?.data?.created_at && new Date(job.data.created_at).toLocaleDateString()}
          </p>
        </div>
      </div>

      {job?.data?.status === 'running' && (
        <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-4">Progress</h3>
          <div className="space-y-2">
            <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded-full overflow-hidden">
              <div
                className="h-full bg-indigo-600 transition-all duration-500"
                style={{ width: `${wsMessage?.progress || job?.data?.progress || 0}%` }}
              />
            </div>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              {wsMessage?.current_step || job?.data?.current_step || 'Processing...'}
            </p>
          </div>
        </div>
      )}

      {job?.data?.error_message && (
        <div className="bg-red-50 dark:bg-red-900 shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-red-800 dark:text-red-200 mb-2">Error</h3>
          <p className="text-sm text-red-700 dark:text-red-300">{job.data.error_message}</p>
        </div>
      )}

      <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
        <h3 className="text-lg font-medium text-gray-900 dark:text-white mb-4">Configuration</h3>
        <pre className="bg-gray-50 dark:bg-gray-900 p-4 rounded text-xs overflow-auto">
          {JSON.stringify(job?.data?.config, null, 2)}
        </pre>
      </div>
    </div>
  );
}
