import {lazy, Suspense} from 'react';
import {Navigate, Route, Routes} from 'react-router';
import {Yerlesim} from '@/components/Yerlesim';
import HomePage from '@/pages/HomePage';
import NotFoundPage from '@/pages/NotFoundPage';

// Ortak ekran parçalarının canlı örnekleri: yalnız geliştirme kipinde açılır.
const TasarimPage = import.meta.env.DEV ? lazy(() => import('@/pages/TasarimPage')) : null;

// Bu proje yalnız bu bilgisayarda çalışır: giriş ekranı ve sunucu yoktur. Yeni sayfa buraya ve src/lib/menu.ts
// dosyasına birlikte eklenir.
export default function App() {
  return (
    <Routes>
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
      <Route element={<Yerlesim />}>
        <Route path="/" element={<HomePage />} />
        <Route path="/home" element={<Navigate to="/" replace />} />
      </Route>
      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
}
