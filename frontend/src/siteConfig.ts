/// <reference types="vite/client" />

const isLocalDev =
  typeof window !== 'undefined' &&
  (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1');

const apiOrigin = import.meta.env.VITE_API_ORIGIN?.replace(/\/+$/, '');
export const API_BASE = (import.meta.env.VITE_API_BASE_URL || (apiOrigin ? apiOrigin + '/api' : '/api')).replace(/\/+$/, '');

const gazetteOrigin = import.meta.env.VITE_GAZETTE_URL || (isLocalDev ? 'http://127.0.0.1:8001' : '');
export const GAZETTE_URL = gazetteOrigin
  ? gazetteOrigin.replace(/\/+$/, '').replace(/\/gazette$/, '') + '/gazette'
  : '/gazette';

export const PORTAL_URL = import.meta.env.VITE_PORTAL_URL || (isLocalDev ? 'http://127.0.0.1:5173/' : '/');
export const LAB_URL = import.meta.env.VITE_LAB_URL || (isLocalDev ? 'http://127.0.0.1:5174/' : '/lab');
