import React from 'react';
import { Loader2 } from 'lucide-react';

export default function LoadingSpinner({
  size = 'md',
  message = 'Processing credit data...',
  inline = false,
}) {
  const sizeMap = {
    sm: 'w-4 h-4',
    md: 'w-6 h-6',
    lg: 'w-10 h-10',
  };

  if (inline) {
    return (
      <div className="inline-flex items-center gap-2 text-slate-500 text-xs">
        <Loader2 className={`${sizeMap[size] || 'w-4 h-4'} animate-spin text-blue-600`} />
        {message && <span>{message}</span>}
      </div>
    );
  }

  return (
    <div className="flex flex-col items-center justify-center p-12 text-center space-y-3">
      <div className="relative">
        <div className="w-12 h-12 rounded-full border-2 border-slate-100 border-t-blue-600 animate-spin"></div>
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-2 h-2 rounded-full bg-blue-600"></div>
        </div>
      </div>
      {message && (
        <p className="text-xs font-medium text-slate-600 animate-pulse tracking-wide">
          {message}
        </p>
      )}
    </div>
  );
}
