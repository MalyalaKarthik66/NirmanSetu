/// <reference types="vite/client" />

const apiOrigin = import.meta.env.VITE_API_ORIGIN?.replace(/\/+$/, '');
export const API_BASE = (import.meta.env.VITE_API_BASE_URL || (apiOrigin ? apiOrigin + '/api' : '/api')).replace(/\/+$/, '');
const gazetteOrigin = import.meta.env.VITE_GAZETTE_URL || 'http://127.0.0.1:8001';
export const GAZETTE_URL = gazetteOrigin.replace(/\/+$/, '').replace(/\/gazette$/, '') + '/gazette';
export const PORTAL_URL = import.meta.env.VITE_PORTAL_URL || 'http://127.0.0.1:5173/';
export const LAB_URL = import.meta.env.VITE_LAB_URL || 'http://127.0.0.1:5174/';
