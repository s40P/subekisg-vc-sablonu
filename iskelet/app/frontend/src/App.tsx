import {lazy, Suspense} from 'react';
import {Navigate, Route, Routes} from 'react-router';
import {AuthGuard} from '@/components/auth/AuthGuard';
import {Yerlesim} from '@/components/Yerlesim';
import {GeneratedRoutes} from '@/generated/routes';
import HomePage from '@/pages/HomePage';
import LoginPage from '@/pages/LoginPage';
import NotFoundPage from '@/pages/NotFoundPage';

// Ortak ekran parçalarının canlı örnekleri: yalnız geliştirme kipinde açılır, yayın paketine girmez.
const TasarimPage = import.meta.env.DEV ? lazy(() => import('@/pages/TasarimPage')) : null;

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      {TasarimPage && (
        <Route
          path="/tasarim/*"
          element={
            <Suspense fallback={null}>
              <TasarimPage />
            </Suspense>
          }
        />
      )}
      <Route element={<AuthGuard />}>
        <Route element={<Yerlesim />}>
          <Route path="/" element={<HomePage />} />
          <Route path="/home" element={<Navigate to="/" replace />} />
          {GeneratedRoutes}
        </Route>
      </Route>
      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
}
