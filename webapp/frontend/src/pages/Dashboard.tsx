import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { projectsApi, jobsApi } from '../lib/api';
import { FolderKanban, Briefcase, Clock, CheckCircle } from 'lucide-react';

export default function Dashboard() {
  const { data: projects } = useQuery({
    queryKey: ['projects'],
    queryFn: () => projectsApi.list({ limit: 5 }),
  });

  const { data: jobs } = useQuery({
    queryKey: ['jobs'],
    queryFn: () => jobsApi.list({ limit: 5 }),
  });

  const stats = [
    {
      name: 'Total Projects',
      value: projects?.data?.length || 0,
      icon: FolderKanban,
      color: 'bg-blue-500',
    },
    {
      name: 'Active Jobs',
      value: jobs?.data?.filter((j: any) => j.status === 'running').length || 0,
      icon: Clock,
      color: 'bg-yellow-500',
    },
    {
      name: 'Completed Jobs',
      value: jobs?.data?.filter((j: any) => j.status === 'completed').length || 0,
      icon: CheckCircle,
      color: 'bg-green-500',
    },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900 dark:text-white">Dashboard</h2>
        <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
          Welcome to FaceSwap Enterprise
        </p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {stats.map((stat) => (
          <div
            key={stat.name}
            className="bg-white dark:bg-gray-800 overflow-hidden shadow rounded-lg"
          >
            <div className="p-5">
              <div className="flex items-center">
                <div className={`flex-shrink-0 ${stat.color} rounded-md p-3`}>
                  <stat.icon className="h-6 w-6 text-white" />
                </div>
                <div className="ml-5 w-0 flex-1">
                  <dl>
                    <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                      {stat.name}
                    </dt>
                    <dd className="text-lg font-medium text-gray-900 dark:text-white">
                      {stat.value}
                    </dd>
                  </dl>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Recent Projects */}
      <div className="bg-white dark:bg-gray-800 shadow rounded-lg">
        <div className="px-4 py-5 sm:px-6 border-b border-gray-200 dark:border-gray-700">
          <h3 className="text-lg leading-6 font-medium text-gray-900 dark:text-white">
            Recent Projects
          </h3>
        </div>
        <div className="divide-y divide-gray-200 dark:divide-gray-700">
          {projects?.data?.map((project: any) => (
            <Link
              key={project.id}
              to={`/projects/${project.id}`}
              className="block hover:bg-gray-50 dark:hover:bg-gray-700"
            >
              <div className="px-4 py-4 sm:px-6">
                <div className="flex items-center justify-between">
                  <p className="text-sm font-medium text-indigo-600 dark:text-indigo-400 truncate">
                    {project.name}
                  </p>
                  <div className="ml-2 flex-shrink-0 flex">
                    <p className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200">
                      Active
                    </p>
                  </div>
                </div>
                {project.description && (
                  <p className="mt-2 text-sm text-gray-500 dark:text-gray-400">
                    {project.description}
                  </p>
                )}
              </div>
            </Link>
          ))}
        </div>
        <div className="px-4 py-4 sm:px-6 border-t border-gray-200 dark:border-gray-700">
          <Link
            to="/projects"
            className="text-sm font-medium text-indigo-600 dark:text-indigo-400 hover:text-indigo-500"
          >
            View all projects
          </Link>
        </div>
      </div>
    </div>
  );
}
