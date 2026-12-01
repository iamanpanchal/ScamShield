import { Navigate, Route, Routes } from 'react-router-dom'
import { ProtectedRoute } from './components/auth/ProtectedRoute'
import { AuthProvider, useAuth } from './context/AuthContext'
import { ApplicationsPage } from './pages/ApplicationsPage'
import { CandidatesPage } from './pages/CandidatesPage'
import { CandidateDetailPage } from './pages/CandidateDetailPage'
import { JobsPage } from './pages/JobsPage'
import { LandingPage } from './pages/LandingPage'
import { LoginPage } from './pages/LoginPage'
import { RegisterPage } from './pages/RegisterPage'
import { AdminDashboardPage } from './pages/dashboards/AdminDashboardPage'
import { CandidateDashboardPage } from './pages/dashboards/CandidateDashboardPage'
import { HRDashboardPage } from './pages/dashboards/HRDashboardPage'
import { RecruiterDashboardPage } from './pages/dashboards/RecruiterDashboardPage'

function DashboardRedirect() {
  const { user, isLoading } = useAuth()
  if (isLoading) return null
  if (!user) return <Navigate to="/login" replace />
  return <Navigate to={`/dashboard/${user.role}`} replace />
}

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="/dashboard" element={<DashboardRedirect />} />

      <Route
        path="/dashboard/hr"
        element={
          <ProtectedRoute allowedRoles={['hr', 'admin']}>
            <HRDashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/dashboard/recruiter"
        element={
          <ProtectedRoute allowedRoles={['recruiter', 'hr', 'admin']}>
            <RecruiterDashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/dashboard/candidate"
        element={
          <ProtectedRoute allowedRoles={['candidate', 'admin']}>
            <CandidateDashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/dashboard/admin"
        element={
          <ProtectedRoute allowedRoles={['admin']}>
            <AdminDashboardPage />
          </ProtectedRoute>
        }
      />

      <Route
        path="/candidates"
        element={
          <ProtectedRoute allowedRoles={['recruiter', 'hr', 'admin']}>
            <CandidatesPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/candidates/:candidateId"
        element={
          <ProtectedRoute allowedRoles={['recruiter', 'hr', 'admin', 'candidate']}>
            <CandidateDetailPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/jobs"
        element={
          <ProtectedRoute allowedRoles={['candidate', 'recruiter', 'hr', 'admin']}>
            <JobsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/applications"
        element={
          <ProtectedRoute allowedRoles={['candidate', 'recruiter', 'hr', 'admin']}>
            <ApplicationsPage />
          </ProtectedRoute>
        }
      />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}

export default function App() {
  return (
    <AuthProvider>
      <AppRoutes />
    </AuthProvider>
  )
}
