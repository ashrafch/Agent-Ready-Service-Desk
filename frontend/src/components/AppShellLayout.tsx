import { AppShell, Group, NavLink, Text, Title } from '@mantine/core';
import { Bot, ClipboardCheck, Factory, Gauge, LifeBuoy, Users } from 'lucide-react';
import type { ReactNode } from 'react';
import { Link, useLocation } from 'react-router-dom';

const links = [
  { to: '/', label: 'Dashboard', icon: Gauge },
  { to: '/customers', label: 'Customers', icon: Users },
  { to: '/machines', label: 'Machines', icon: Factory },
  { to: '/interventions', label: 'Interventions', icon: LifeBuoy },
  { to: '/approvals', label: 'Approvals', icon: ClipboardCheck },
  { to: '/agent', label: 'Agent', icon: Bot },
];

export function AppShellLayout({ children }: { children: ReactNode }) {
  const location = useLocation();

  return (
    <AppShell header={{ height: 64 }} navbar={{ width: 250, breakpoint: 'sm' }} padding="md">
      <AppShell.Header>
        <Group h="100%" px="md" justify="space-between">
          <Title order={3}>Agent-Ready Service Portal</Title>
          <Text size="sm" c="dimmed">
            Industrial service operations
          </Text>
        </Group>
      </AppShell.Header>
      <AppShell.Navbar p="sm">
        {links.map((link) => {
          const Icon = link.icon;
          return (
            <NavLink
              key={link.to}
              component={Link}
              to={link.to}
              label={link.label}
              active={location.pathname === link.to}
              leftSection={<Icon size={18} />}
            />
          );
        })}
      </AppShell.Navbar>
      <AppShell.Main>{children}</AppShell.Main>
    </AppShell>
  );
}
