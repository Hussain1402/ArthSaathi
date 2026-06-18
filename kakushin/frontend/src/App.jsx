/** ArthSaathi — Root Application Component. */

import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import ProtectedRoute from './components/ProtectedRoute';
import CoachPanel from './components/CoachPanel';
import LoginPage from './pages/LoginPage';
import OnboardingPage from './pages/OnboardingPage';
import GardenPage from './pages/GardenPage';
import ArenaPage from './pages/ArenaPage';
import PanchayatPage from './pages/PanchayatPage';

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public routes */}
        <Route path="/login" element={<LoginPage />} />

        {/* Protected routes */}
        <Route
          path="/onboard"
          element={
            <ProtectedRoute>
              <OnboardingPage />
            </ProtectedRoute>
          }
        />
        <Route
          path="/garden"
          element={
            <ProtectedRoute>
              <GardenPage />
            </ProtectedRoute>
          }
        />
        <Route
          path="/arena"
          element={
            <ProtectedRoute>
              <ArenaPage />
            </ProtectedRoute>
          }
        />
        <Route
          path="/panchayat"
          element={
            <ProtectedRoute>
              <PanchayatPage />
            </ProtectedRoute>
          }
        />

        {/* Default redirect */}
        <Route path="*" element={<Navigate to="/login" replace />} />
      </Routes>

      {/* Global overlays */}
      <CoachPanel />
    </BrowserRouter>
  );
}
