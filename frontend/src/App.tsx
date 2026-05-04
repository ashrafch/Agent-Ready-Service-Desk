import { Navigate, Route, Routes } from 'react-router-dom';

import { AppShellLayout } from './components/AppShellLayout';
import { AgentPage } from './pages/AgentPage';
import { ApprovalsPage } from './pages/ApprovalsPage';
import { CustomersPage } from './pages/CustomersPage';
import { DashboardPage } from './pages/DashboardPage';
import { InterventionsPage } from './pages/InterventionsPage';
import { MachinesPage } from './pages/MachinesPage';

export function App() {
  return (
    <AppShellLayout>
      <Routes>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/customers" element={<CustomersPage />} />
        <Route path="/machines" element={<MachinesPage />} />
        <Route path="/interventions" element={<InterventionsPage />} />
        <Route path="/approvals" element={<ApprovalsPage />} />
        <Route path="/agent" element={<AgentPage />} />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </AppShellLayout>
  );
}
