import {StrictMode} from 'react';
import {createRoot} from 'react-dom/client';
import {BrowserRouter} from 'react-router';
import App from './App';
import {IntlProvider} from '@/contexts/IntlContext';
import {kayitliTema, temaUygula} from '@/tasarim/tema';
import './globals.css';

temaUygula(kayitliTema());

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <BrowserRouter>
      <IntlProvider>
        <App />
      </IntlProvider>
    </BrowserRouter>
  </StrictMode>,
);
