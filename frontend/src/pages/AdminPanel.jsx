import { useState } from 'react';
import {
  Users,
  ShieldCheck,
  UserCheck,
  Activity,
  Search,
  Settings,
  Shield,
} from 'lucide-react';

import { useAuth } from '../context/AuthContext';

const initialUsers = [
  { id: 1, name: 'Saurabh Sen', email: 'saurabh.auth2026@example.com', role: 'admin', status: 'Active' },
  { id: 2, name: 'Rahul Sharma', email: 'rahul@example.com', role: 'analyst', status: 'Active' },
  { id: 3, name: 'Priya Verma', email: 'priya@example.com', role: 'user', status: 'Active' },
  { id: 4, name: 'Amit Kumar', email: 'amit@example.com', role: 'user', status: 'Inactive' },
];

export default function AdminPanel() {
  const { user } = useAuth();

  console.log('Logged-in user:', user);

  const [users, setUsers] = useState(initialUsers);
  const [search, setSearch] = useState('');

  const filteredUsers = users.filter(u =>
    `${u.name} ${u.email} ${u.role}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  const toggleStatus = (id) => {
    setUsers(prev =>
      prev.map(u =>
        u.id === id
          ? {
              ...u,
              status: u.status === 'Active' ? 'Inactive' : 'Active',
            }
          : u
      )
    );
  };

  const stats = [
    { title: 'Total Users', value: users.length, icon: Users },
    {
      title: 'Administrators',
      value: users.filter(u => u.role === 'admin').length,
      icon: ShieldCheck,
    },
    {
      title: 'Analysts',
      value: users.filter(u => u.role === 'analyst').length,
      icon: Activity,
    },
    {
      title: 'Active Users',
      value: users.filter(u => u.status === 'Active').length,
      icon: UserCheck,
    },
  ];

  return (
    <div className="p-6 space-y-6 bg-slate-50 min-h-screen">

      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <p className="text-sm text-blue-600 font-semibold">
            SYSTEM CONTROL
          </p>

          <h1 className="text-2xl font-bold text-slate-900">
            Admin Dashboard
          </h1>

          <p className="text-sm text-slate-500 mt-1">
            Manage users and system access.
          </p>
        </div>

        <div className="bg-blue-100 text-blue-700 p-3 rounded-xl">
          <Shield className="w-6 h-6" />
        </div>
      </div>

      {/* Statistics */}
      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
        {stats.map((stat, index) => {
          const Icon = stat.icon;

          return (
            <div
              key={index}
              className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm"
            >
              <div className="flex justify-between items-center">
                <p className="text-sm text-slate-500">{stat.title}</p>
                <Icon className="w-5 h-5 text-blue-600" />
              </div>

              <h2 className="text-3xl font-bold text-slate-900 mt-3">
                {stat.value}
              </h2>
            </div>
          );
        })}
      </div>

      {/* User Management */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm">

        <div className="p-5 border-b border-slate-200 flex flex-col sm:flex-row justify-between gap-4">
          <div>
            <h2 className="font-bold text-slate-900">
              User Management
            </h2>

            <p className="text-xs text-slate-500 mt-1">
              Manage user accounts and access status.
            </p>
          </div>

          <div className="relative">
            <Search className="w-4 h-4 absolute left-3 top-3 text-slate-400" />

            <input
              type="text"
              placeholder="Search users..."
              value={search}
              onChange={e => setSearch(e.target.value)}
              className="border border-slate-200 rounded-lg pl-9 pr-4 py-2 text-sm outline-none focus:border-blue-500"
            />
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left">

            <thead className="bg-slate-50 text-xs uppercase text-slate-500">
              <tr>
                <th className="p-4">User</th>
                <th className="p-4">Role</th>
                <th className="p-4">Status</th>
                <th className="p-4">Action</th>
              </tr>
            </thead>

            <tbody>
              {filteredUsers.map(u => (
                <tr
                  key={u.id}
                  className="border-t border-slate-100 hover:bg-slate-50"
                >
                  <td className="p-4">
                    <p className="font-semibold text-sm text-slate-800">
                      {u.name}
                    </p>

                    <p className="text-xs text-slate-500">
                      {u.email}
                    </p>
                  </td>

                  <td className="p-4">
                    <span
                      className={`px-3 py-1 rounded-full text-xs font-semibold ${
                        u.role === 'admin'
                          ? 'bg-purple-100 text-purple-700'
                          : u.role === 'analyst'
                          ? 'bg-blue-100 text-blue-700'
                          : 'bg-slate-100 text-slate-600'
                      }`}
                    >
                      {u.role.toUpperCase()}
                    </span>
                  </td>

                  <td className="p-4">
                    <span
                      className={`text-xs font-semibold ${
                        u.status === 'Active'
                          ? 'text-emerald-600'
                          : 'text-red-500'
                      }`}
                    >
                      {u.status}
                    </span>
                  </td>

                  <td className="p-4">
                    <button
                      onClick={() => toggleStatus(u.id)}
                      className="text-xs font-semibold text-blue-600 hover:text-blue-800"
                    >
                      {u.status === 'Active' ? 'Deactivate' : 'Activate'}
                    </button>
                  </td>
                </tr>
              ))}

              {filteredUsers.length === 0 && (
                <tr>
                  <td colSpan="4" className="p-8 text-center text-slate-400">
                    No users found.
                  </td>
                </tr>
              )}
            </tbody>

          </table>
        </div>
      </div>

      {/* Information */}
      <div className="bg-blue-50 border border-blue-100 p-4 rounded-xl flex gap-3">
        <Settings className="w-5 h-5 text-blue-600 flex-shrink-0" />

        <p className="text-xs text-blue-800">
          Admin dashboard demo: user records are currently sample frontend
          data. Backend integration is pending.
        </p>
      </div>

    </div>
  );
}